# Run the certificates

Use Python 3 with SymPy; exploratory scans and proposal generation also use NumPy and SciPy. From replays/:

    python certify_hesse_782.py
    python verify_15_hesse_rank_dual.py
    python certify_hesse_double_tetra_user.py
    python verify_hesse_tetra_competitors.py
    python verify_hesse_tetra_to_trine.py
    python certify_universal_2plus2_owner_0137.py
    python verify_generic_roof.py
    python verify_existing_roof_gate.py

To reproduce the numerical only scout, run python verify_15_frames.py. The dual proposal generator generate_15_hesse_rank_dual.py needs no run to verify proofs, and can overwrite its local seed JSON; use a scratch copy. Generating new approximate seeds is not an exact certificate. The delivered scripts and seeds provide supporting exact checks, not a mechanization of every mathematical argument in the notes.
