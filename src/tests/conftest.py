"""Конфигурация pytest."""

import os
import sys
from pathlib import Path

# Добавляем src в путь для импортов
src_path = Path(__file__).parent
sys.path.insert(0, str(src_path))

# Для subprocess тестов устанавливаем PYTHONPATH
os.environ["PYTHONPATH"] = str(src_path)
