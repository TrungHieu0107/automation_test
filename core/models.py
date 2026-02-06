from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class TestStep:
    step_number: int
    action: str
    selector: Optional[str] = None
    value: Optional[str] = None
    expected: Optional[str] = None

@dataclass
class TestCase:
    name: str
    steps: List[TestStep] = field(default_factory=list)

@dataclass
class TestResult:
    test_name: str
    status: str  # "PASS" or "FAIL"
    start_time: float
    end_time: float
    error_message: Optional[str] = None
    screenshot_path: Optional[str] = None
    logs: List[str] = field(default_factory=list)

    @property
    def duration(self) -> float:
        return self.end_time - self.start_time
