#!/usr/bin/env python3
"""
Simple test script to verify Pb2 module imports
"""
import os
import sys

# Add the Pb2 directory to the path
script_dir = os.path.dirname(os.path.abspath(__file__))
pb2_path = os.path.join(script_dir, 'Pb2')
if pb2_path not in sys.path:
    sys.path.insert(0, pb2_path)

print("Testing Pb2 imports...")
print(f"Script directory: {script_dir}")
print(f"Pb2 path: {pb2_path}")
print(f"Pb2 path in sys.path: {pb2_path in sys.path}")

try:
    import DEcwHisPErMsG_pb2
    print("✓ DEcwHisPErMsG_pb2 imported successfully")
except Exception as e:
    print(f"✗ Failed to import DEcwHisPErMsG_pb2: {e}")

try:
    import MajoRLoGinrEs_pb2
    print("✓ MajoRLoGinrEs_pb2 imported successfully")
except Exception as e:
    print(f"✗ Failed to import MajoRLoGinrEs_pb2: {e}")

try:
    import PorTs_pb2
    print("✓ PorTs_pb2 imported successfully")
except Exception as e:
    print(f"✗ Failed to import PorTs_pb2: {e}")

try:
    import MajoRLoGinrEq_pb2
    print("✓ MajoRLoGinrEq_pb2 imported successfully")
except Exception as e:
    print(f"✗ Failed to import MajoRLoGinrEq_pb2: {e}")

try:
    import sQ_pb2
    print("✓ sQ_pb2 imported successfully")
except Exception as e:
    print(f"✗ Failed to import sQ_pb2: {e}")

try:
    import Team_msg_pb2
    print("✓ Team_msg_pb2 imported successfully")
except Exception as e:
    print(f"✗ Failed to import Team_msg_pb2: {e}")

print("Test completed.")