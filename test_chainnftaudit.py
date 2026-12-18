# test_chainnftaudit.py
"""
Tests for ChainNFTAudit module.
"""

import unittest
from chainnftaudit import ChainNFTAudit

class TestChainNFTAudit(unittest.TestCase):
    """Test cases for ChainNFTAudit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ChainNFTAudit()
        self.assertIsInstance(instance, ChainNFTAudit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ChainNFTAudit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
