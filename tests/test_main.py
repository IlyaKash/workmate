import pytest
import tempfile
import os
import csv
from main import read_csv_files, main
import sys
from io import StringIO


class TestMainIntegration:
    def create_test_csv(self, rows):
        """Создает временный CSV файл с правильным форматированием"""
        fd, path = tempfile.mkstemp(suffix='.csv')
        try:
            with os.fdopen(fd, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=rows[0].keys())
                writer.writeheader()
                writer.writerows(rows)
            return path
        except:
            os.unlink(path)
            raise

    def test_read_csv_files_single_file(self):
        """Тест чтения одного CSV файла"""
        csv_rows = [
            {
                "name": "Alex Ivanov",
                "position": "Developer", 
                "completed_tasks": "45",
                "performance": "4.8",
                "skills": "Python",
                "team": "API Team",
                "experience_years": "5"
            },
            {
                "name": "Maria Petrova",
                "position": "Manager",
                "completed_tasks": "38", 
                "performance": "4.7",
                "skills": "React",
                "team": "Web Team",
                "experience_years": "4"
            }
        ]
        
        file_path = self.create_test_csv(csv_rows)
        
        try:
            data = read_csv_files([file_path])
            assert len(data) == 2
            assert data[0]['name'] == 'Alex Ivanov'
            assert data[1]['position'] == 'Manager'
        finally:
            os.unlink(file_path)

    def test_read_csv_files_multiple_files(self):
        """Тест чтения нескольких CSV файлов"""
        csv_rows1 = [
            {
                "name": "Alex Ivanov",
                "position": "Developer",
                "completed_tasks": "45",
                "performance": "4.8", 
                "skills": "Python",
                "team": "API Team",
                "experience_years": "5"
            }
        ]
        
        csv_rows2 = [
            {
                "name": "Maria Petrova", 
                "position": "Manager",
                "completed_tasks": "38",
                "performance": "4.7",
                "skills": "React",
                "team": "Web Team",
                "experience_years": "4"
            }
        ]
        
        file1 = self.create_test_csv(csv_rows1)
        file2 = self.create_test_csv(csv_rows2)
        
        try:
            data = read_csv_files([file1, file2])
            assert len(data) == 2
            assert data[0]['position'] == 'Developer'
            assert data[1]['position'] == 'Manager'
        finally:
            os.unlink(file1)
            os.unlink(file2)

    def test_read_csv_files_not_found(self):
        """Тест обработки отсутствующего файла"""
        with pytest.raises(SystemExit):
            read_csv_files(['nonexistent_file.csv'])

    def test_read_csv_files_invalid_format(self):
        """Тест обработки файла с неверным форматом"""
        invalid_content = "invalid,csv,content\n1,2,3"
        
        fd, path = tempfile.mkstemp(suffix='.csv')
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as f:
                f.write(invalid_content)
            
            # прочитае, но данные будут не в том формате
            data = read_csv_files([path])
            assert len(data) == 1
        finally:
            os.unlink(path)

    def test_main_with_invalid_report(self):
        """Тест main с невалидным отчетом"""
        csv_rows = [
            {
                "name": "Test User",
                "position": "Developer",
                "completed_tasks": "10",
                "performance": "4.5",
                "skills": "Python",
                "team": "Test Team",
                "experience_years": "2"
            }
        ]
        
        file_path = self.create_test_csv(csv_rows)
        
        try:
            original_argv = sys.argv
            original_stderr = sys.stderr
            
            sys.argv = ['main.py', '--files', file_path, '--report', 'invalid_report']

            captured_stderr = StringIO()
            sys.stderr = captured_stderr
            
            try:
                with pytest.raises(SystemExit):
                    main()
                
                stderr_output = captured_stderr.getvalue()
                assert 'Unknown report' in stderr_output
                
            finally:
                sys.argv = original_argv
                sys.stderr = original_stderr
                
        finally:
            os.unlink(file_path)

    def test_read_csv_files_with_different_lang(self):
        """Тест чтения CSV файлов с кириллицей"""
        csv_rows = [
            {
                "name": "Иван Иванов",
                "position": "Developer",
                "completed_tasks": "45", 
                "performance": "4.8",
                "skills": "Python",
                "team": "API Team",
                "experience_years": "5"
            }
        ]
        
        file_path = self.create_test_csv(csv_rows)
        
        try:
            data = read_csv_files([file_path])
            assert len(data) == 1
            assert data[0]['name'] == 'Иван Иванов'
        finally:
            os.unlink(file_path)