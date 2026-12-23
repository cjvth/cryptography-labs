#include <iostream>
#include <vector>
#include <cstdint>
#include <optional>
#include <span>
#include <exception>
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
    const std::unordered_set<size_t> trusted = {1, 8, 6};
    constexpr size_t signed_by = 5;

    if (const auto trace = find_chain(signed_by, trusted)) {
        for (const auto i: *trace) {
            cout << i << " ";
        }
        cout << endl;
    } else {
        cout << "No path" << endl;
    }
}
