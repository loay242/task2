import unittest
from unittest.mock import patch, MagicMock
from employee_repositry import EmployeeRepository   
import requests
class TestEmployeeRepository(unittest.TestCase):
    @patch('requests.get')
    def test_get_employees_success(self, mock_get):
        mock_data = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"}
        ]
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_data
        mock_get.return_value = mock_response

        repo = EmployeeRepository()
        employees = repo.get_employees()

        self.assertEqual(len(employees), 3)
        self.assertEqual([e['id'] for e in employees], [1, 2, 3])
        self.assertEqual(employees[0]['name'], 'Bob')

    @patch('requests.get')
    def test_get_employees_sorting(self, mock_get):
        mock_data = [
            {"id": 2, "name": "Charlie", "position": "Designer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 3, "name": "Alice", "position": "Developer"}
        ]
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_data
        mock_get.return_value = mock_response
        repo = EmployeeRepository()
        employees = repo.get_employees()
        sorted_ids = [emp['id'] for emp in employees]
        self.assertEqual(sorted_ids, sorted(sorted_ids))

    @patch('requests.get')
    def test_get_employees_error_handling(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        repo = EmployeeRepository()
        employees = repo.get_employees()

        self.assertEqual(employees, [])


if __name__ == '__main__':
    unittest.main()