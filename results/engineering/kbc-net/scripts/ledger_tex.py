"""Claim index for the mathematical text and the frozen reports."""
def render(gates):
    rows=[
    ('L2','Double centering','Hollow symmetric','Proved','--','Sec. 2'),
    ('P3','Active residual and cost','Real cross','Proved','--','Sec. 3'),
    ('N3','Bitwise reconstruction','Rounded sum','Refuted','K','I2'),
    ('T4','Selected contraction','Full incidence','Proved','--','Sec. 4'),
    ('S4','Mode error identity','Projection','Proved','--','Sec. 4'),
    ('P5','Threshold and attention','Fixed widths','Proved','--','Sec. 5'),
    ('N5','Perfect selection','Seed zero','Refuted','KA','Precision'),
    ('T6a','Signed rank bound','Coordinates','Proved','--','Sec. 6'),
    ('T6b','Strict descent and motion','Fixed graph','Conditional','--','Sec. 6'),
    ('N6','Universal strict descent','Single edge','Refuted','--','Sec. 6')]
    for key,name in [('G','GMT'),('B','BMH'),('K','KBC')]:
        for idx,(test,title,status) in enumerate(gates[key],1):
            title=title.translate(str.maketrans({'_':r'\_', '^':r'\textasciicircum{}','≥':r'$\ge$','≤':r'$\le$','×':r'$\times$','ᵀ':r'$^\top$','→':r'$\to$','¹':'1','⁶':'6','³':'3','~':r'$\sim$',';':',',':':','}))
            rows.append((key+str(idx),title,name,status,'Gates',test))
    for k in ('K','C'):
        for i in ('1','2','3','4','5','6','6b','7'):
            rows.append((k+'I'+i,{'1':'Full rank','2':'Residual','3':'Sample modes','4':'Metric','5':'Geometry','6':'Transfers','6b':'Chunks','7':'All variants'}[i], 'MLX' if k=='K' else 'CUDA','PASS',k,'Sec. 8'))
    rows.extend([
      ('P0','Initial device suite','L4','FAIL','Test','Sec. 8'),
      ('P1','Original parity','FP32','FAIL','Parity','Sec. 8'),
      ('P2','Revised forward limits','FP32','PASS','Parity','Sec. 8'),
      ('P3r','Common gradient bound','Repeats','Conflict','Repeat','Sec. 8'),
      ('P4','Pivot sensitivity','CPU','Observed','Solver','Sec. 8'),
      ('A','Agreement lead','M4 and L4','Observed','Bench','Means'),
      ('B','Removal effects','M4','Descriptive','KA','Seed zero'),
      ('D','Rank control','M4 and L4','Observed','Bench','Errors'),
      ('R1','Agreement lead','RNA','Observed','Bench','Means'),
      ('R1n','Long-range recovery','RNA','Zero','Bench','Recall'),
      ('R2','Bond error lead','QM9','Observed','Bench','Means'),
      ('C','Forward and step limits','All devices','Measured','Scale','Grid'),
      ('Cp','Matched speed ratio','PCIe','Measured','Scale','Ratio'),
      ('L','Historical billing','Snapshot','Checked','Cost','Sum'),
      ('O1','Broad transfer','New splits','Open','--','Sec. 13'),
      ('O2','Gradient stability','New solvers','Open','--','Sec. 13')])
    return '\n'.join([r'\small\setlength{\tabcolsep}{3pt}',r'\begin{longtable}{l>{\raggedright\arraybackslash}p{5.3cm}llll}',r'\toprule ID & Statement & Scope & Status & JSON & Verifier\\\midrule\endhead']+[' & '.join(row)+r'\\' for row in rows]+[r'\bottomrule\end{longtable}\normalsize',''])
