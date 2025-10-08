def tricky_questions():
    # Checking identity and equality for empty lists
    print("\n1. Empty Lists")
    a, b = [], []
    print(a == b, " # True, same contents")  # Lists have the same content
    print(a is b, " # False, different objects")  # Different memory locations
    print(id(a), id(b), " # Different IDs")
    
    # Checking identity and equality for non-empty lists
    print("\n2. Non-Empty Lists")
    c, d = [1], [1]
    print(c == d, " # True, same contents")
    print(c is d, " # False, different objects")
    print(id(c), id(d), " # Different IDs")
    
    # Tuples are immutable and often share references
    print("\n3. Empty Tuples")
    e, f = (), ()
    print(e == f, " # True, same contents")
    print(e is f, " # True, tuples are interned")
    print(id(e), id(f), " # Same ID")
    
    # Non-empty tuples may not share references
    print("\n4. Non-Empty Tuples")
    g, h = (1,), (1,)
    print(g == h, " # True, same contents")
    print(g is h, " # False, different objects")
    print(id(g), id(h), " # Different IDs")
    
    # Dictionaries are mutable, so new ones have different references
    print("\n5. Empty Dictionaries")
    i, j = {}, {}
    print(i == j, " # True, same contents")
    print(i is j, " # False, different objects")
    print(id(i), id(j), " # Different IDs")
    
    print("\n6. Non-Empty Dictionaries")
    k, l = {"a": 1}, {"a": 1}
    print(k == l, " # True, same contents")
    print(k is l, " # False, different objects")
    print(id(k), id(l), " # Different IDs")
    
    # Sets also do not share references
    print("\n7. Empty Sets")
    m, n = set(), set()
    print(m == n, " # True, same contents")
    print(m is n, " # False, different objects")
    print(id(m), id(n), " # Different IDs")
    
    print("\n8. Non-Empty Sets")
    o, p = {1}, {1}
    print(o == p, " # True, same contents")
    print(o is p, " # False, different objects")
    print(id(o), id(p), " # Different IDs")
    
    # None is a singleton, so it always shares the same reference
    print("\n9. None Type")
    print(None == None, " # True, same singleton")
    print(None is None, " # True, only one None exists")
    print(id(None), " # Same ID always")
    
    # Empty strings are interned, so they share references
    print("\n10. Empty String")
    q, r = "", ""
    print(q == r, " # True, same contents")
    print(q is r, " # True, interned empty strings")
    print(id(q), id(r), " # Same ID")
    
    # Non-empty strings are also usually interned if they are simple
    print("\n11. Non-Empty String")
    s, t = "hello", "hello"
    print(s == t, " # True, same contents")
    print(s is t, " # True, strings are interned")
    print(id(s), id(t), " # Same ID")
    
    # Small integers (-5 to 256) are cached
    print("\n12. Small Integers")
    u, v = 256, 256
    print(u is v, " # True, small integers are cached")
    print(id(u), id(v), " # Same ID")
    
    # Large integers may not be cached
    print("\n13. Large Integers")
    w, x = 257, 257
    print(w is x, " # May be False, large integers are not always cached")
    print(id(w), id(x), " # May be different")
    
    # Floating-point arithmetic can have precision errors
    print("\n14. Floating-Point Precision Issues")
    print(0.1 + 0.2 == 0.3, " # False, due to floating-point precision errors")
    
    # Lists inside tuples can be modified due to mutability
    print("\n15. Mutability of Lists Inside Tuples")
    mutable_tuple = ([],)
    mutable_tuple[0].append(1)
    print(mutable_tuple, " # Shows tuple containing a modified list")
    print(id(mutable_tuple[0]), " # Same ID, list is modified in place")
    
    # Boolean evaluation of different values
    print("\n16. Boolean Evaluation")
    print(bool('False'), " # True, non-empty strings evaluate to True")
    print(bool(0.0), " # False, zero evaluates to False")
    
if __name__ == "__main__":
    tricky_questions()

# Printing a statement about mutable types (list, set, dictionary)
print("All List, Set, Dictionary are mutable")

# Demonstrating List Mutability
li1 = [1, 2, 3]  # Creating a list
li2 = li1         # Assigning li2 to point to the same list object as li1
li1.append(4)     # Modifying the list by appending an element to li1
# Printing the modified list and comparing the IDs of both lists (li1 and li2)
print(li1, id(li1), li2, id(li2))

# Demonstrating Dictionary Mutability
dic1 = {'name': 'parmeet'}  # Creating a dictionary
dic2 = dic1                # Assigning dic2 to point to the same dictionary as dic1
dic1['id'] = 1             # Modifying the dictionary by adding a new key-value pair
# Printing the modified dictionary and comparing the IDs of both dictionaries (dic1 and dic2)
print(dic1, id(dic1), dic2, id(dic2))

# Demonstrating Set Mutability
set1 = {1, 2, 3}  # Creating a set
set2 = set1       # Assigning set2 to point to the same set object as set1
set1.add(4)       # Modifying the set by adding an element to set1
# Printing the modified set and comparing the IDs of both sets (set1 and set2)
print(set1, id(set1), set2, id(set2))

# Demonstrating String Immutability
str1 = "parm"     # Creating a string
str2 = str1       # Assigning str2 to point to the same string object as str1
try:
    str1[2] = 't'  # Trying to modify a specific character of the string (which is immutable)
except:
    # Catching the exception and printing an error message since strings are immutable
    print("Can't assign str1[2] = 't' due to immutable")
# Printing the string and comparing the IDs of both strings (str1 and str2)
print(str1, id(str1), str2, id(str2))