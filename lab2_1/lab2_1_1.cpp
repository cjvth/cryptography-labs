#include <iostream>
#include <vector>
#include <optional>
#include <span>
#include <exception>
#include <queue>
#include <cstdint>
#include <sstream>
#include <unordered_set>

using namespace std;

static const vector<std::vector<char> > authorities = {
    {
        {2, 1, 1, 0, 0, 0, 0, 0, 0},
        {1, 2, 0, 1, 0, 0, 0, 0, 0},
        {1, 0, 2, 1, 1, 1, 0, 0, 0},
        {0, 1, 1, 2, 0, 0, 0, 0, 0},
        {0, 0, 1, 0, 2, 0, 0, 0, 0},
        {0, 0, 1, 0, 0, 2, 0, 0, 0},
        {0, 0, 0, 0, 0, 0, 2, 1, 0},
        {0, 0, 0, 0, 0, 0, 1, 2, 1},
        {0, 0, 0, 0, 0, 0, 0, 1, 2},
    }
};


static optional<vector<size_t> > find_chain(const size_t signed_by, const unordered_set<size_t> &trusted) {
    const size_t len = authorities.size();
    if (len == 0)
        return {};
    if (authorities[0].size() != len || len >= SIZE_MAX / 2)
        terminate();

    vector<size_t> trace(len, -1);
    queue<size_t> next;

    trace[signed_by] = -2;
    next.push(signed_by);
    size_t found = -1;

    while (!next.empty()) {
        size_t cur = next.front();
        next.pop();

        if (trusted.contains(cur)) {
            found = cur;
            break;
        }

        for (size_t i = 0; i < len; ++i) {
            if (authorities[cur][i] == 1 && trace[i] == -1) {
                next.push(i);
                trace[i] = cur;
            }
        }
    }

    if (found == -1) {
        return {};
    }
    vector<size_t> chain;
    size_t cur = found;
    do {
        chain.push_back(cur);
        cur = trace[cur];
    } while (cur != -2);
    return chain;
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
            cout << "Found CA trace from trusted to given:" << endl;
            for (const auto i: *trace) {
                cout << i << " ";
            }
            cout << endl;
        } else {
            cout << "No path" << endl;
        }
        cout << endl;
    }
}
