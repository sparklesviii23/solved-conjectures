// (c) 2026 Vlad-Andrei Pomirleanu
// Shared storage. The host spells binary16 as a two-byte cell.
#define ROWS_D 1024u
#define COLUMNS_D 64u
#define CLASSES_D 256u
#define HEADS_D 8u
#define MATRIX_D (64u*64u+HEADS_D*64u*CLASSES_D)
#define WEIGHTS_D (MATRIX_D+HEADS_D*CLASSES_D)
struct DenseIn {
    float x[ROWS_D*64];
    unsigned char labels[ROWS_D*8];
    float loss[ROWS_D*8];
    float weight[WEIGHTS_D];
    float gradient[WEIGHTS_D];
    HalfCell xh[ROWS_D*64],xl[ROWS_D*64];
    HalfCell wh[MATRIX_D],wl[MATRIX_D];
};
struct DenseWork {
    float hidden[ROWS_D*64];
    HalfCell hh[ROWS_D*64],hl[ROWS_D*64];
    HalfCell eh[ROWS_D*8*256],el[ROWS_D*8*256];
    float part[ROWS_D*8*64];
    HalfCell dh[ROWS_D*64],dl[ROWS_D*64];
};
