"""Generate primal proposals for the single-ray replacement path."""
from propose import main

if __name__=="__main__":
    main([[(k,0),(16,0),(-16,0)] for k in range(4,17)],"path.json.gz")
