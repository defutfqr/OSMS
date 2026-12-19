#include <iostream>

using namespace std;

const int N = 31;

void gold(int x_init, int y_init, int out[N]) {
    int x[5], y[5];
    for (int i = 0; i < 5; i++) {
        x[4 - i] = (x_init >> i) & 1;
        y[4 - i] = (y_init >> i) & 1;
    }

    for (int i = 0; i < N; i++) {
        out[i] = x[4] ^ y[4];
        int fb_x = x[3] ^ x[4];
        int fb_y = y[1] ^ y[4];
        for (int j = 4; j > 0; j--) {
            x[j] = x[j - 1];
            y[j] = y[j - 1];
        }
        x[0] = fb_x;
        y[0] = fb_y;
    }
}

double corr(int a[N], int b[N]) {
    int same = 0, diff = 0;
    for (int i = 0; i < N; i++) {
        if (a[i] == b[i]) same++;
        else diff++;
    }
    return (double)(same - diff) / N;
}

int main() {
    int num = 6;
    int g1[N];
    gold(num, num + 7, g1);
    cout << "Posledovatelnost 1: ";
    for (int i = 0; i < N; i++) cout << g1[i];
    cout << "\n\n";
    cout << "Sdvig | Posledovatelnost                | Avtokorrelyaciya\n";
    for (int shift = 0; shift <= N; shift++) {
        int shifted[N];
        for (int i = 0; i < N; i++) {
            shifted[(i + shift) % N] = g1[i];
        }

        cout << shift << "\t| ";
        for (int i = 0; i < N; i++) cout << shifted[i];
        cout << " | " << corr(g1, shifted) << "\n";
    }

    int g2[N];
    gold(num + 1, (num + 7) - 5, g2);
    cout << "\nPosledovatelnost 2: ";
    for (int i = 0; i < N; i++) cout << g2[i];
    cout << "\n";
    cout << "Vzaimnaya korrelyaciya: " << corr(g1, g2) << "\n";
    return 0;
}
