import unittest
import test_module

loader = unittest.TestLoader()
suite = loader.loadTestsFromModule(test_module)
runner = unittest.TextTestRunner()
runner.run(suite)