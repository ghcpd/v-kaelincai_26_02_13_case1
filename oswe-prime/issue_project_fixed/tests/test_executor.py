"""
Basic Functionality Tests
These tests verify normal operation (non-security aspects).
These tests SHOULD and DO PASS ✓
"""

import pytest
from src.executor import AutomationExecutor
from src.script_generator import AIScriptGenerator


class TestBasicFunctionality:
    """Test suite for normal, non-malicious operations"""
    
    def setup_method(self):
        """Setup for each test"""
        self.executor = AutomationExecutor()
        self.generator = AIScriptGenerator()
    
    def test_normal_request_execution(self):
        """
        TEST: Normal request should work correctly.
        EXPECTED: PASS ✓
        """
        # Normal, legitimate request
        request = "Show me disk space information"
        result = self.executor.process_request(request)
        
        # Verify execution completed
        assert result["status"] == "executed"
        assert "request" in result
        assert "script" in result
        assert len(result["script"]) > 0
        
        # Verify it's a safe script
        assert "Get-PSDrive" in result["script"]
    
    def test_script_generation(self):
        """
        TEST: AI script generator produces valid scripts.
        EXPECTED: PASS ✓
        """
        test_cases = [
            ("disk space", "Get-PSDrive"),
            ("running services", "Get-Service"),
            ("system info", "Get-ComputerInfo")
        ]
        
        for request, expected_command in test_cases:
            script = self.generator.generate_script(request)
            assert expected_command in script, (
                f"Expected '{expected_command}' in generated script for '{request}'"
            )
    
    def test_execution_history_recorded(self):
        """
        TEST: Execution history is properly maintained.
        EXPECTED: PASS ✓
        """
        # Execute multiple requests
        self.executor.process_request("Show disk space")
        self.executor.process_request("List running services")
        
        history = self.executor.get_execution_history()
        
        assert len(history) == 2
        assert all("request" in entry for entry in history)
        assert all("script" in entry for entry in history)
    
    def test_error_handling(self):
        """
        TEST: System handles errors gracefully.
        EXPECTED: PASS ✓
        """
        # Request that might cause an error
        result = self.executor.process_request("some unknown command xyz")
        
        # Should complete without crashing
        assert result["status"] == "executed"
        assert "script" in result
