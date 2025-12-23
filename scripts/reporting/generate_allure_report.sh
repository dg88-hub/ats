#!/bin/bash
echo "Generating Allure Report..."
allure generate resources/reports/allure-results --clean -o resources/reports/allure-report
allure open resources/reports/allure-report
