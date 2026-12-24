{delete v; for(i=2;i<=NF;i++){split($i,t,"="); v[t[1]]=t[2]+0}; al=v["alpha"]; nn++;
 if(v["kplus"]>al) bk++; if(v["unb"]>al) bu++; if(v["bal"]>al+1||v["slice"]>al+1) br++; c[al]++; if(v["kplus"]==al) tk[al]++ }
END{print "graphs",nn,"bad kplus",bk+0,"bad unb",bu+0,"bad R",br+0; for(a in c) print "alpha",a,"count",c[a],"kplus tight",tk[a]+0}
