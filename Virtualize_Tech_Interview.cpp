// Find out odd times present one element in array
#include <iostream>
#include <map>
using namespace std;
int main()
{
    // Write C++ code here
    int arr[100] = {4, 6, 6, 9, 8, 8, 9, 9, 4, 2, 2, 7, 7, 7, 7};
    map<int, int> mp;
    int n = sizeof(arr) / sizeof(arr[0]); // use only this not size,or length they dont work
    for (int i = 0; i < n; i++)
    {
        mp[arr[i]]++;
    }
    for (auto it : mp)
    {
        if (it.second % 2 != 0)
        {
            cout << "\n"
                 << it.first;
        }
    }
    return 0;
}

// // Pattern
// #include <iostream>
// using namespace std;
// int main()
// {
//     // Write C++ code here
//     for (int i = 0; i < 5; i++)
//     {
//         for (int j = i; j < 5; j++)
//         {
//             cout << " ";
//         }
//         cout << "*";
//         for (int k = 0; k < i * 2; k++)
//         {
//             cout << " ";
//         }
//         if (i != 0)
//         {
//             cout << "*";
//         }
//         cout << "\n";
//     }
//     for (int i = 5; i > -1; i--)
//     {
//         for (int j = 5; j > i; j--)
//         {
//             cout << " ";
//         }
//         cout << "*";
//         for (int k = i * 2; k > 0; k--)
//         {
//             cout << " ";
//         }
//         if (i != 0)
//         {
//             cout << "*";
//         }
//         cout << "\n";
//     }
//     return 0;
// }

// // Rotate Matrix by 90 degree

// // longest substring without repeating characters
// #include <unordered_map>
// class Solution
// {
// public:
//     int lengthOfLongestSubstring(string s)
//     {
//         int maxLength = 0;
//         int left = 0;
//         unordered_map<char, int> lastSeen;
//         for (int right = 0; right < s.length(); right++)
//         {
//             if (lastSeen.find(s[right]) != lastSeen.end())
//             {
//                 left = lastSeen[s[right]] + 1;
//             }
//             maxLength = max(maxLength, right - left + 1);
//             lastSeen[s[right]] = right;
//         }

//         return maxLength;
//     }
// };