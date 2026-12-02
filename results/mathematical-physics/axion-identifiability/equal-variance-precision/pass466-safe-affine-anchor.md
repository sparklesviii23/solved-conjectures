# Pass466: a calibrated endpoint breaks the common-affine gain ambiguity

Use the one-pressure model with aperture W=Z²∈[0,1], absolute science gain G>0 and known relative scale. Observe two science jet magnitudes d=G m1, e=G(m2/12+m1²/4), where m_j=E W^j and 0<m2<m1<1. The monitor reports M_j=b+a m_j for j=1,2 with a>0, and a standard M_c=b+ac at known input c. If c lies outside the open interval (0,1), these finite observations identify G uniquely. This needs only two jets and two moment readings; the standard c=1 is the exactly known normalization moment, so if the same monitor can read it, no new unknown moment is introduced.

If M_c=M_1, then m1=c by positive a and the first jet gives G. Otherwise let R=(M_c−M_2)/(M_c−M_1). The unknown t=1/G must satisfy
    3 d² t² +(R d−12e)t+c(1−R)=0,
because m1=dt and m2=12et−3d²t². For c≥1 the ratio is >1 so the constant term is negative. For c<0 the ratio is <1 and c<0, giving the same sign. The leading coefficient is positive, so there is exactly one positive root. For c=0 the constant term is zero and dividing by t>0 gives a unique admissible root. This is universal only for the stated anchor experiment, and assumes the monitor applies the *same* affine response to all three readings.

On compact guards keeping d away from zero and |M_c−M_1| away from zero, the recovered root is locally Lipschitz uniformly on a compact physical t range, including the c=0 case with compact gains. For c≠0 the negative constant means the two roots have opposite signs, so the positive root derivative is at least 3d²t; for c=0 use the linear formula. This stability statement does not encompass an unknown moment-dependent monitor response.
