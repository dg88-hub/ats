"""
Test data factory for generating synthetic test data.

This module uses Faker library to generate realistic test data
for various domains (healthcare, banking) while ensuring HIPAA compliance
by not using real PII.

Example:
    >>> from framework.data_management.data_factory import data_factory
    >>> patient = data_factory.generate_patient_data()
    >>> print(patient['first_name'])
    'John'
"""

from faker import Faker
import random
from typing import Dict, Any
from datetime import datetime, timedelta


class DataFactory:
    """
    Factory for generating synthetic test data across multiple domains.
    
    Uses Faker library to create realistic but fake data for testing,
    ensuring compliance with privacy regulations (HIPAA, GDPR).
    """

    def __init__(self, locale: str = 'en_US'):
        """
        Initialize DataFactory with specified locale.
        
        Args:
            locale: Faker locale for data generation (default: 'en_US')
        """
        self.faker = Faker(locale)
        Faker.seed(0)  # For reproducible data in tests

    def generate_patient_data(self) -> Dict[str, Any]:
        """
        Generate synthetic patient data for healthcare testing.
        
        Returns:
            Dictionary containing patient information:
                - first_name: Patient's first name
                - last_name: Patient's last name
                - dob: Date of birth (YYYY-MM-DD)
                - ssn: Social Security Number (format: XXX-XX-XXXX)
                - email: Email address
                - phone: Phone number
                - address: Full address
                
        Example:
            >>> patient = data_factory.generate_patient_data()
            >>> print(patient['first_name'])
            'Alice'
        """
        return {
            "first_name": self.faker.first_name(),
            "last_name": self.faker.last_name(),
            "dob": self.faker.date_of_birth(minimum_age=18, maximum_age=90).strftime('%Y-%m-%d'),
            "ssn": self.faker.ssn(),
            "email": self.faker.email(),
            "phone": self.faker.phone_number(),
            "address": self.faker.address().replace('\n', ', '),
            "gender": random.choice(['M', 'F', 'Other']),
            "blood_type": random.choice(['A+', 'A-', 'B+', 'B-', 'O+', 'O-', 'AB+', 'AB-'])
        }

    def generate_banking_transaction(self) -> Dict[str, Any]:
        """
        Generate synthetic banking transaction data.
        
        Returns:
            Dictionary containing transaction information:
                - transaction_id: Unique transaction identifier
                - amount: Transaction amount (2 decimal places)
                - currency: Currency code (USD, EUR, GBP)
                - timestamp: Transaction timestamp
                - type: Transaction type (debit/credit)
                - description: Transaction description
                
        Example:
            >>> txn = data_factory.generate_banking_transaction()
            >>> print(txn['amount'])
            '150.75'
        """
        return {
            "transaction_id": self.faker.uuid4(),
            "amount": round(random.uniform(10.00, 5000.00), 2),
            "currency": random.choice(['USD', 'EUR', 'GBP']),
            "timestamp": datetime.now().isoformat(),
            "type": random.choice(['debit', 'credit']),
            "description": self.faker.bs(),
            "merchant": self.faker.company(),
            "category": random.choice(['groceries', 'utilities', 'entertainment', 'healthcare'])
        }

    def generate_user_credentials(self, role: str = "user") -> Dict[str, str]:
        """
        Generate user credentials for login testing.
        
        Args:
            role: User role (user/admin/guest)
            
        Returns:
            Dictionary with username and password
        """
        return {
            "username": self.faker.user_name(),
            "password": self.faker.password(length=12, special_chars=True),
            "role": role,
            "email": self.faker.email()
        }

    def generate_address(self) -> Dict[str, str]:
        """
        Generate complete address information.
        
        Returns:
            Dictionary with address components
        """
        return {
            "street": self.faker.street_address(),
            "city": self.faker.city(),
            "state": self.faker.state_abbr(),
            "zip": self.faker.zipcode(),
            "country": "USA"
        }


# Global singleton instance
data_factory = DataFactory()

__all__ = ['DataFactory', 'data_factory']
