"""Generate a candidate without invoking assumptions on omitted cost traces."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-anchor-lift'))
import slack
original=slack.mark
def bare(*args):
    for k,n,b in original(*args):
        if k[0][0] in ('low','high'):
            yield k,n,[{} for _ in b]
        else:
            yield k,n,b
slack.mark=bare
if __name__=='__main__':slack.main()
