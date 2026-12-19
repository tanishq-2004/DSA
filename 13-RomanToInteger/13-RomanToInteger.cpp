// Last updated: 12/20/2026, 2:20:45 AM
class Solution {
public:
    int romanToInt(string s) {
        auto valueOf = [](char symbol) {
            switch (symbol) {
                case 'I': return 1;
                case 'V': return 5;
                case 'X': return 10;
                case 'L': return 50;
                case 'C': return 100;
                case 'D': return 500;
                case 'M': return 1000;
                default: return 0;
            }
        };

        int total = 0;
        int next = 0;
        for (auto it = s.rbegin(); it != s.rend(); ++it) {
            const int current = valueOf(*it);
            total += current < next ? -current : current;
            next = current;
        }
        return total;
    }
};