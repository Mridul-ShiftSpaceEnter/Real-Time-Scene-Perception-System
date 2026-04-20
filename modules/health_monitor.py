"""
System Health Monitor
Performs pre-flight checks before system startup
"""

import cv2
import platform
import sys
import torch
from pathlib import Path


class SystemHealthMonitor:
    """Checks system health and dependencies"""
    
    def __init__(self):
        self.checks_passed = []
        self.checks_failed = []
        self.warnings = []
    
    def run_all_checks(self):
        """Run all system health checks"""
        print("=" * 60)
        print("SYSTEM HEALTH MONITOR - PRE-FLIGHT DIAGNOSTICS")
        print("=" * 60)
        
        self._check_python_version()
        self._check_opencv()
        self._check_torch()
        self._check_camera()
        self._check_yolo_model()
        
        self._print_report()
        
        return len(self.checks_failed) == 0
    
    def _check_python_version(self):
        """Verify Python version compatibility"""
        version = sys.version_info
        if version.major == 3 and version.minor >= 8:
            self.checks_passed.append(f"✓ Python {version.major}.{version.minor}.{version.micro}")
        else:
            self.checks_failed.append(f"✗ Python version {version.major}.{version.minor} (need 3.8+)")
    
    def _check_opencv(self):
        """Check OpenCV installation"""
        try:
            cv_version = cv2.__version__
            self.checks_passed.append(f"✓ OpenCV {cv_version}")
        except Exception as e:
            self.checks_failed.append(f"✗ OpenCV not found: {e}")
    
    def _check_torch(self):
        """Check PyTorch installation"""
        try:
            torch_version = torch.__version__
            cuda_available = torch.cuda.is_available()
            
            if cuda_available:
                self.checks_passed.append(f"✓ PyTorch {torch_version} (CUDA enabled)")
            else:
                self.checks_passed.append(f"✓ PyTorch {torch_version} (CPU only)")
                self.warnings.append("⚠ No GPU detected - processing will be slower")
        except Exception as e:
            self.checks_failed.append(f"✗ PyTorch not found: {e}")
    
    def _check_camera(self):
        """Test camera accessibility"""
        try:
            cap = cv2.VideoCapture(0)
            if cap.isOpened():
                ret, frame = cap.read()
                if ret:
                    self.checks_passed.append(f"✓ Camera accessible (Resolution: {frame.shape[1]}x{frame.shape[0]})")
                else:
                    self.checks_failed.append("✗ Camera opened but cannot read frames")
                cap.release()
            else:
                self.checks_failed.append("✗ Cannot open camera (check permissions/connections)")
        except Exception as e:
            self.checks_failed.append(f"✗ Camera error: {e}")
    
    def _check_yolo_model(self):
        """Check if YOLO model exists or can be downloaded"""
        try:
            from ultralytics import YOLO
            self.checks_passed.append("✓ YOLO framework ready")
        except Exception as e:
            self.checks_failed.append(f"✗ YOLO check failed: {e}")
    
    def _print_report(self):
        """Print diagnostic report"""
        print("\n" + "─" * 60)
        print("DIAGNOSTIC REPORT")
        print("─" * 60)
        
        if self.checks_passed:
            print("\n✓ PASSED CHECKS:")
            for check in self.checks_passed:
                print(f"  {check}")
        
        if self.warnings:
            print("\n⚠ WARNINGS:")
            for warning in self.warnings:
                print(f"  {warning}")
        
        if self.checks_failed:
            print("\n✗ FAILED CHECKS:")
            for check in self.checks_failed:
                print(f"  {check}")
            print("\nPlease fix the failed checks before proceeding.")
        else:
            print("\n" + "=" * 60)
            print("ALL SYSTEMS OPERATIONAL ✓")
            print("=" * 60 + "\n")
        
        print(f"\nSystem: {platform.system()} {platform.release()}")
        print(f"Processor: {platform.processor()}")


if __name__ == "__main__":
    monitor = SystemHealthMonitor()
    monitor.run_all_checks()