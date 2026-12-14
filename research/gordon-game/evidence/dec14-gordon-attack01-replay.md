Replay notes for dec14-gordon-attack01.py.

The finite stress test uses A's uniform safe policy, prioritizing an exit whenever possible, otherwise taking any safe move. A finite empty safety menu counts as failure without a claim about the position's actual outcome. Every completed run is replayed in ordinary rather than translated coordinates, checking distinct positions, colors, terminal status and, for a goal, which player took the target. Mode 0 is uniform. Mode 1 can maliciously preserve O while erasing two I late. Mode 2 can delay direct hits. The latter two use up to floor(p/1000) overrides, a heuristic finite test NOT the necessarily much smaller constant in the theorem. Both seats are tried equally often. No results here constitute minimax, an effective threshold or support for extrapolating the winner in unrestricted play.

127 0 100 {'goal': 48, 'no-safe': 30, 'other-win': 10, 'loss': 12} max plies 117 max safe fallbacks 14 max delay 8
509 0 100 {'no-safe': 1, 'goal': 99} max plies 461 max safe fallbacks 44 max delay 8
2039 0 48 {'goal': 48} max plies 1617 max safe fallbacks 44 max delay 9
2039 1 48 {'goal': 48} max plies 1649 max safe fallbacks 53 max delay 5
2039 2 48 {'goal': 48} max plies 1611 max safe fallbacks 35 max delay 11
8191 0 12 {'goal': 12} max plies 6170 max safe fallbacks 35 max delay 4
8191 1 12 {'goal': 12} max plies 6194 max safe fallbacks 40 max delay 1
8191 2 12 {'goal': 12} max plies 6205 max safe fallbacks 25 max delay 24
32749 0 4 {'goal': 4} max plies 24469 max safe fallbacks 24 max delay 7
32749 1 4 {'goal': 4} max plies 24492 max safe fallbacks 29 max delay 2
32749 2 4 {'goal': 4} max plies 24598 max safe fallbacks 36 max delay 66
