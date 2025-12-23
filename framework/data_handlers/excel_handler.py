"""
Excel file handler for data-driven testing.

This module provides utilities for reading and writing Excel files,
supporting both .xlsx and .xls formats for test data management.

Example:
    >>> from framework.data_handlers.excel_handler import ExcelHandler
    >>> handler = ExcelHandler()
    >>> data = handler.read_excel('test_data.xlsx')
    >>> print(data[0]['username'])
"""

import pandas as pd
from typing import List, Dict, Any
from pathlib import Path
from framework.utilities.logger import log


class ExcelHandler:
    """
    Handler for Excel file operations in test automation.
    
    Supports reading test data from Excel files and writing test results
    back to Excel for reporting purposes.
    """

    def read_excel(self, file_path: str, sheet_name: str = 0) -> List[Dict[str, Any]]:
        """
        Read Excel file and return data as list of dictionaries.
        
        Each row becomes a dictionary with column headers as keys.
        
        Args:
            file_path: Path to Excel file (.xlsx or .xls)
            sheet_name: Sheet name or index (default: first sheet)
            
        Returns:
            List of dictionaries, one per row
            
        Raises:
            FileNotFoundError: If Excel file doesn't exist
            ValueError: If sheet_name doesn't exist
            
        Example:
            >>> handler = ExcelHandler()
            >>> users = handler.read_excel('users.xlsx', 'LoginData')
            >>> for user in users:
            ...     print(user['username'], user['password'])
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"Excel file not found: {file_path}")
        
        log.info(f"Reading Excel file: {file_path}, sheet: {sheet_name}")
        
        try:
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            # Convert to list of dictionaries
            data = df.to_dict('records')
            log.info(f"Loaded {len(data)} rows from Excel")
            return data
        except Exception as e:
            log.error(f"Failed to read Excel file: {e}")
            raise

    def write_excel(self, file_path: str, data: List[Dict[str, Any]], 
                   sheet_name: str = 'Sheet1') -> None:
        """
        Write data to Excel file.
        
        Args:
            file_path: Output Excel file path
            data: List of dictionaries to write
            sheet_name: Name of the sheet to create
            
        Example:
            >>> results = [
            ...     {'test': 'test_login', 'status': 'PASSED'},
            ...     {'test': 'test_logout', 'status': 'FAILED'}
            ... ]
            >>> handler.write_excel('results.xlsx', results, 'TestResults')
        """
        if not data:
            log.warning("No data to write to Excel")
            return
        
        log.info(f"Writing {len(data)} rows to {file_path}")
        
        df = pd.DataFrame(data)
        df.to_excel(file_path, sheet_name=sheet_name, index=False)
        log.info(f"Excel file created: {file_path}")

    def read_specific_columns(self, file_path: str, columns: List[str], 
                             sheet_name: str = 0) -> List[Dict[str, Any]]:
        """
        Read only specific columns from Excel file.
        
        Args:
            file_path: Path to Excel file
            columns: List of column names to read
            sheet_name: Sheet name or index
            
        Returns:
            List of dictionaries with only specified columns
        """
        df = pd.read_excel(file_path, sheet_name=sheet_name, usecols=columns)
        return df.to_dict('records')

    def get_sheet_names(self, file_path: str) -> List[str]:
        """
        Get list of sheet names from Excel file.
        
        Args:
            file_path: Path to Excel file
            
        Returns:
            List of sheet names
        """
        xl_file = pd.ExcelFile(file_path)
        return xl_file.sheet_names


__all__ = ['ExcelHandler']
