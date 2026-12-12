import os,sys,stream
if os.getenv('Q5'):
    from quint import run
elif os.getenv('Q'):
    from quartic import run
else:
    from wide import run
if __name__=='__main__':run(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
