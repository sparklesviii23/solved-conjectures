from fit import *
if __name__=="__main__":
    seq=sorted(set(coarse+list(range(6200,7601,100))+list(range(12800,15801,250))+[500,9500,18000,22000,28000,33000,50000]))
    scan(seq,.797,25,'path.json.gz')
