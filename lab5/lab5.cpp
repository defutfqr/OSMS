#include <iostream>
#include <string>
#include <cstdlib>

using namespace std;

const string G = "11111101";
const int CRC_LEN = 7;

string CRC(string data) {
    int n = data.size();
    for (int i = 0; i <= n - (int)G.size(); i++) {
        if (data[i] == '1') {
            for (int j = 0; j < (int)G.size(); j++) {
                data[i + j] = (data[i + j] == G[j]) ? '0' : '1';
            }
        }
    }
    return data.substr(n - CRC_LEN);
}

string Data(int len) {
    string s = "";
    for (int i = 0; i < len; i++) {
        s += (rand() % 2 == 0) ? '0' : '1';
    }
    return s;
}

bool error(string packet) {
    string rem = CRC(packet);
    for (char c : rem) {
        if (c == '1') return true;
    }
    return false;
}

int main() {
    srand(42);
    int N1 = 26;
    string data1 = Data(N1);
    string crc1 = CRC(data1 + string(CRC_LEN, '0'));
    string packet1 = data1 + crc1;
    cout << "Dannye: " << data1 << "\n";
    cout << "CRC:    " << crc1 << "\n";
    cout << "Paket:  " << packet1 << "\n";
    cout << "Oshibka pri prieme: " << (error(packet1) ? "EST" : "NET") << "\n\n";

    int N2 = 250;
    string data2 = Data(N2);
    string crc2 = CRC(data2 + string(CRC_LEN, '0'));
    string packet2 = data2 + crc2;

    cout << "CRC: " << crc2 << "\n";
    cout << "Oshibka pri prieme: " << (error(packet2) ? "EST" : "NET") << "\n\n";

    int detected = 0;
    int not_detected = 0;
    int total_bits = N2 + CRC_LEN;

    for (int i = 0; i < total_bits; i++) {
        string bad_packet = packet2;
        bad_packet[i] = (bad_packet[i] == '0') ? '1' : '0';

        if (error(bad_packet)) {
            detected++;
        } else {
            not_detected++;
        }
    }

    cout << "Vsego iteraciy:   " << total_bits << "\n";
    cout << "Obnaruzheno:      " << detected << "\n";
    cout << "Ne obnaruzheno:   " << not_detected << "\n";

    return 0;
}
