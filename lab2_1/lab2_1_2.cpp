#include <iostream>
#include <vector>
#include <cstdint>
#include <optional>
#include <span>
#include <exception>
#include <sstream>
#include <unordered_set>

using namespace std;

static const vector<size_t> authorities = {static_cast<size_t>(-1), 0, 0, 1, 1, 2, 2, 6, static_cast<size_t>(-1), 8};


static optional<vector<size_t> > find_chain(const size_t signed_by, const unordered_set<size_t> &trusted) {
    const size_t len = authorities.size();
    if (len == 0)
        return {};
    if (len >= SIZE_MAX / 2)
        terminate();

    vector<size_t> chain;
    size_t cur = signed_by;

    do {
        chain.push_back(cur);
        if (trusted.contains(cur)) {
            return chain;
        }
        cur = authorities[cur];
    } while (cur != -1);

    return {};
}


int main() {
    while (true) {
        string line;
        cout << "Trusted CAs: ";
        getline(cin, line);
        stringstream ss(line);
        unordered_set<size_t> trusted;
        size_t x;
        while (ss >> x)
            trusted.insert(x);
        size_t signed_by;
        cout << "Certificate signed by: ";
        cin >> signed_by;
        cin.ignore(numeric_limits<streamsize>::max(), '\n');

        if (const auto trace = find_chain(signed_by, trusted)) {
            cout << "Found CA trace from given to trusted:" << endl;
            for (const auto i: *trace) {
                cout << i << " ";
            }
            cout << endl;
        } else {
            cout << "No trace" << endl;
        }
        cout << endl;
    }
}
