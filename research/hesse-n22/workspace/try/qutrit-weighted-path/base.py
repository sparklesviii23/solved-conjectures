import scan
from fine import additional
import numpy as np
class Reduced(scan.Fit):
    def __init__(self,grids):
        super().__init__(grids)
        keep=np.array([max(p[:2])<3 for p in self.rules])
        self.rules=[p for p,t in zip(self.rules,keep) if t]
        self.W=self.W[:,keep].copy()
if __name__=="__main__":
    scan.Fit=Reduced
    scan.scan(additional(),.79845,40,'basic')
