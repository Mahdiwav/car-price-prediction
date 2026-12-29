import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import Mock

from sklearn.preprocessing import LabelEncoder

from car_ai import predict_price


class PredictPriceTests(unittest.TestCase):
    def setUp(self):
        self.encoders = {
            'name': LabelEncoder().fit(['Peugeot 206', 'Sedan']),
            'transmission': LabelEncoder().fit(['automatic', 'manual']),
            'fuel': LabelEncoder().fit(['diesel', 'electric', 'gasoline']),
            'body_status': LabelEncoder().fit(['damaged', 'dented', 'fully painted', 'no paint']),
        }
        self.car = {
            'car_name': 'Peugeot 206',
            'car_year': 1399,
            'car_mileage': 45000,
            'car_transmission': 'manual',
            'car_fuel': 'gasoline',
            'car_body_status': 'no paint',
        }
        self.model = Mock()

    def test_unknown_category_reports_the_field_without_predicting(self):
        for encoder in self.encoders.values():
            encoder.transform = Mock(wraps=encoder.transform)

        for field, label in [
            ('car_name', 'نام ماشین'),
            ('car_transmission', 'گیربکس'),
            ('car_fuel', 'سوخت'),
            ('car_body_status', 'بدنه'),
        ]:
            with self.subTest(field=field):
                car = {**self.car, field: 'unknown'}
                with redirect_stdout(StringIO()) as output:
                    result = predict_price(**car, label_encoders=self.encoders, model=self.model)

                self.assertIsNone(result)
                for encoder in self.encoders.values():
                    encoder.transform.assert_not_called()
                self.model.predict.assert_not_called()
                self.assertIn(label, output.getvalue())
                self.assertIn('unknown', output.getvalue())

    def test_known_categories_preserve_training_feature_order_and_values(self):
        self.model.predict.return_value = [12345]
        result = predict_price(**self.car, label_encoders=self.encoders, model=self.model)

        self.assertEqual(result, 12345)
        features = self.model.predict.call_args.args[0]
        self.assertEqual(
            list(features.columns),
            ['year', 'mileage', 'name', 'transmission', 'fuel', 'body_status'],
        )
        self.assertEqual(features.values.tolist(), [[1399, 45000, 0, 1, 2, 3]])
