"""Generate the all-length arithmetic patch from the pinned prior checkout."""
from pathlib import Path
import sys
p = Path(sys.argv[1]) / 'GrayNecklaces'
def read(name): return (p / (name + '.lean')).read_text()
def save(name,s): (p / (name + '.lean')).write_text(s)
f = read('Maximal')
insert = '''/-- Arithmetic input: distinct maximal admissible windows have disjoint interiors. -/
def MaxWindowDisjoint : Prop :=
  ∀ {p b j b' j' : ℕ}, IsMaxWin p b j → IsMaxWin p b' j' →
    ∀ {y : ℝ}, wT b j < y → y < wR b j → wT b' j' < y → y < wR b' j' →
      b' = b ∧ j' = j

theorem maxWindowDisjoint_of_tuning (h87 : Theorem87) (h9 : TuningNesting) :
    MaxWindowDisjoint := by
  intro p b j b' j' hm hm' y h1 h2 h1' h2'
  exact hm.eq_of_overlap h87 h9 hm' h1 h2 h1' h2'

'''
f = f.replace('/-- The right endpoint of a maximal window',insert+'/-- The right endpoint of a maximal window')
f = f.replace('theorem IsMaxWin.not_interior (h87 : Theorem87) (h9 : TuningNesting)',
              'theorem IsMaxWin.not_interior (hdisj : MaxWindowDisjoint)')
f = f.replace("hm.eq_of_overlap h87 h9 hm' hy1 hy2 hy1' hy2'", "hdisj hm hm' hy1 hy2 hy1' hy2'")
save('Maximal',f)
f = read('CentralMaximal').replace('(h9 : TuningNesting)', '(hdisj : MaxWindowDisjoint)').replace('hm.not_interior h87 h9','hm.not_interior hdisj')
save('CentralMaximal',f)
f = read('WingArithmetic').replace('(h87 : Theorem87) (h9 : TuningNesting)', '(hdisj : MaxWindowDisjoint)').replace('hm1.eq_of_overlap h87 h9 hm2','hdisj hm1 hm2')
save('WingArithmetic',f)
f = read('DeletedRun')
pos = f.rindex('end GrayNecklaces')
f = f[:pos]+'''/-- Local data for an odd lattice gap. The right endpoint may be deleted by a
    window centered strictly beyond it, but never by a fine window. -/
structure OddWindowGap (p σ τ : ℕ) : Prop where
  σ_odd : Odd σ
  τ_odd : Odd τ
  hlt : σ < τ
  τ_lt : τ < 2 ^ p
  center_cap : ∀ m, σ < m → m < τ → 6 * m < 2 ^ p
  gap_deleted : ∀ {s}, Odd s → σ < s → s < τ →
    ∃ b j, IsMaxWin p b j ∧ Del p b j s
  center_between : ∀ {b j s}, IsMaxWin p b j → Del p b j s → σ < s → s < τ →
    σ < b * 2 ^ (p - j) ∧ b * 2 ^ (p - j) < τ
  left_safe : ∀ {b j}, IsWin p b j → ¬ Del p b j σ
  right_safe : ∀ {b j}, IsWin p b j →
    (b * 2 ^ (p - j) ≤ τ ∨ 2 * (p - j) < p) → ¬ Del p b j τ

theorem Consec.toOddWindowGap {p σ τ : ℕ} (hc : Consec p σ τ) (h87 : Theorem87) :
    OddWindowGap p σ τ := by
  have hN := hc.N_ge
  have hτ6 := hc.τ_le h87
  refine ⟨hc.σ_odd, hc.τ_odd, hc.hlt, by omega, ?_, ?_, ?_, ?_, ?_⟩
  · intro m _ hm
    omega
  · intro s ho h1 h2
    exact hc.gap_deleted h87 ho h1 h2
  · intro b j s hm hd h1 h2
    exact hc.center_between h87 hm hd h1 h2
  · intro b j hw hd
    exact hc.not_leader_of_del h87 hw hd (by have := hc.hlt; omega) hc.hσ
  · intro b j hw _ hd
    exact hc.not_leader_of_del h87 hw hd (by omega) hc.hτ

'''+f[pos:]
f = f[:f.rindex('end GrayNecklaces')] + (Path(__file__).parent / 'local-gap-builder.inc').read_text() + 'end GrayNecklaces\n'
save('DeletedRun',f)
f = read('DeletingWindows').replace(' (h87 : Theorem87)','').replace('Consec p σ τ','OddWindowGap p σ τ').replace('include hc hs h87','include hc hs').replace('omit h87 in\n','').replace(' hc h87',' hc').replace('hc.center_between h87','hc.center_between').replace('hc.gap_deleted h87','hc.gap_deleted')
f = f.replace('classify hc hs h87','classify hc hs')
f = f.replace('have := hc.τ_le h87; have := hs.h2; omega','exact hc.center_cap _ hs.h1 hs.h2').replace('    have hτ := hc.τ_le h87\n','')
f = f.replace('have : 6 * (b * 2 ^ (p - j)) < 2 ^ p := by omega','have : 6 * (b * 2 ^ (p - j)) < 2 ^ p := hc.center_cap _ hcen1 hcen2')
save('DeletingWindows',f)
for n in ['RunBound','Reflection','MaskSurvivor','GapSurvivor','WingContradiction','NoLargeWindow']:
    f=read(n).replace('Consec p σ τ','OddWindowGap p σ τ').replace('(h9 : TuningNesting)','(hdisj : MaxWindowDisjoint)').replace('include hc hs h87 h9 h4','include hc hs h87 hdisj h4').replace('omit h9','omit hdisj').replace(' hc h87',' hc').replace('classify hc hs h87','classify hc hs').replace('central_max hc hs h87','central_max hc hs').replace('hc.gap_deleted h87','hc.gap_deleted')
    if n in ['RunBound','Reflection','MaskSurvivor']:
        f=f.replace(' (h87 : Theorem87)','').replace('include hc hs h87','include hc hs')
    if n=='RunBound':
        # Only central_struct uses Theorem87; remaining lemmas are combinatorial.
        f=f.replace('theorem central_struct :', 'theorem central_struct (h87 : Theorem87) :').replace('anti_of_max h87 h9','anti_of_max h87 hdisj').replace('hm.not_interior h87 h9','hm.not_interior hdisj')
    f=f.replace('not_del_near hc hs h87','not_del_near hc hs').replace('run_bound hc hs h87','run_bound hc hs').replace('reflect_del hc hs h87','reflect_del hc hs').replace('frozen hc hs h87','frozen hc hs').replace('sep_contra hc hs h87 h9','sep_contra hc hs hdisj').replace('central_struct hc hs h87 h9 h4','central_struct hc hs hdisj h4 h87').replace('maxwin_order h87 h9','maxwin_order hdisj').replace('wing_contra hc hs h87 h9','wing_contra hc hs h87 hdisj').replace('no_large hc hs h87 h9','no_large hc hs h87 hdisj')
    if n=='GapSurvivor':
        f=f.replace(' (h87 : Theorem87)','').replace('include hc hs h87','include hc hs').replace('(central_max hc hs h4).eq_of_overlap h87 h9 hm','hdisj (central_max hc hs h4) hm').replace('hwm.eq_of_overlap h87 h9 hm','hdisj hwm hm')
    if n=='Reflection':
        f=f.replace('have key : ∀ s, Odd s → σ < s → s < τ → ¬ IsLeader (2 ^ p - 1) (2 * (c * 2 ^ e) - s) := by',
'''have key : ∀ s, Odd s → σ < s → s < τ →
      ∃ b j, IsWin p b j ∧ Del p b j (2 * (c * 2 ^ e) - s) ∧
        (b * 2 ^ (p - j) < τ ∨ 2 * (p - j) < p) := by''')
        f=f.replace('      apply hc.not_leader_of_del h87 hm.1 _ h3','      have hcen : c * 2 ^ (p - (p - e)) < τ := by simpa [show p - (p - e) = e by omega] using hs.h2\n      refine ⟨c, p - e, hm.1, ?_, Or.inl hcen⟩')
        f=f.replace("      exact hc.not_leader_of_del h87 hw' hd' h3","      exact ⟨b', j, hw', hd', Or.inr (by have := hnl b j hm hcen1 hcen2 he; omega)⟩")
        f=f.replace('    have h3 : 3 * (2 * (c * 2 ^ e) - s) < 2 ^ p := by omega\n','')
        f=f.replace('    exact this hc.hτ','    obtain ⟨b, j, hw, hd, hg⟩ := this\n    exact hc.right_safe hw (hg.imp Nat.le_of_lt id) hd').replace('    exact this hc.hσ','    obtain ⟨b, j, hw, hd, _⟩ := this\n    exact hc.left_safe hw hd')
    if n=='NoLargeWindow':
        f=f.replace('/-- **The reflection property** at every odd prime length. -/\ntheorem reflectionCore (h87 : Theorem87) (hdisj : MaxWindowDisjoint) {p : ℕ} (hp : p.Prime)\n    (hodd : Odd p) : ReflectionCore p := by\n  intro σ τ hσ hτ hlt hnone\n  have hc : OddWindowGap p σ τ := ⟨hp, hodd, hσ, hτ, hlt, hnone⟩',
'''/-- Reflection from a local window gap at arbitrary length. -/
theorem reflection_gap (h87 : Theorem87) (hdisj : MaxWindowDisjoint)
    {p σ τ : ℕ} (hc : OddWindowGap p σ τ) :
    ∃ e c, Odd c ∧ σ + τ = 2 * (c * 2 ^ e) ∧ c * 2 ^ e ≤ σ + 2 ^ e ∧ σ < c * 2 ^ e := by
  have hlt := hc.hlt''')
        f=f.replace('  have hτ6 := hc.τ_le h87\n','').replace('exists_split h2 (by omega : τ < 2 ^ p)','exists_split h2 hc.τ_lt').replace('reflection_of_no_large hc hs h87','reflection_of_no_large hc hs')
        f=f.replace('end GrayNecklaces','''/-- The original odd-prime statement is now a wrapper around the local theorem. -/
theorem reflectionCore (h87 : Theorem87) (h9 : TuningNesting) {p : ℕ} (hp : p.Prime)
    (hodd : Odd p) : ReflectionCore p := by
  intro σ τ hσ hτ hlt hnone
  let hc : Consec p σ τ := ⟨hp, hodd, hσ, hτ, hlt, hnone⟩
  exact reflection_gap h87 (maxWindowDisjoint_of_tuning h87 h9) (hc.toOddWindowGap h87)

end GrayNecklaces''')
        f=f.replace('/-- The original odd-prime statement', (Path(__file__).parent / 'rank-corollary.inc').read_text() + '/-- The original odd-prime statement')
    save(n,f)
