import sys
sys.argv=[sys.argv[0],sys.argv[1],'3']
exec(open(sys.argv[0].replace('ex214.py','bo.py')).read().split('if __name__')[0])
z=(0,0,0)
T=[[z,(1,0,0),z],[(1,0,0),z,z],[z,z,z]]   # e1·e2 = e1
print("q=%d Example 2.14: 4-alg"%q,is4(T),"(|BO|,#classes)=",classes(T))
