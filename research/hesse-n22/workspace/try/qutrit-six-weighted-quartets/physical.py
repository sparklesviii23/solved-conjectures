"""Use the six-orbit numerical evaluator for all raised blocks."""
import raised
import check
check.blocks=raised.extra
check.test(*map(int,raised.sys.argv[1:5]))
