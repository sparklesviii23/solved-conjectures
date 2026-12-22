// (c) 2026 Vlad-Andrei Pomirleanu
uint u=thread_position_in_grid.x;
uint row=u/D,channel=u%D;
float a=0.f;
for(int p=offsets[row];p<offsets[row+1];++p)
    a+=derivative[positions[p]*D+channel];
answer[u]=a;
