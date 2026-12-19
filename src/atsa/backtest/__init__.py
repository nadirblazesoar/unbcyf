# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from .engine import BacktestResult, run_backtest
from .evaluate import Evaluation, evaluate_strategy
from .gate import apply_gate, distinct
from .parallel import evaluate_many

__all__ = ["BacktestResult", "Evaluation", "apply_gate", "distinct", "evaluate_many", "evaluate_strategy", "run_backtest"]
