# notes
idx manipulation with idomatic python
control break field, sentinal value that tells the loop when to stop
in every for loop, there is an internal if and goto 
lambda means make function lol
assemble two lists into dicts is izip them together
learn difference between dict and defaultdict

# practice
for i in range(6):
    print i**2
for i in xrange(6): # creates iterator over the range, producing values one at a time
    print i**2
for i in range(len(colors)):
    print colors[i] ## nono lets use simpler and faster like below. like object in objects? 

for color in colors: # cleaner loop
    print color
for color in reversed(colors): # cleaner reversed loop
    print color
for i, color in enumerate(colors): # cleaner loop over collection+indices
    print i, '-->', colors[i]
for name, color in zip(names, colors): # loop two collections
    print name, '-->', color
for name, color in izip(names, colors): # loop two collections
    print name, '-->', color
for color in sorted(color): # ,reverse=True
    print color
for k in d.keys(): # loop over dict keys
    if k.startswith('r):
        del[k]
for k, v in d.iteritems(): # loop over dict keys + values       
    print k, '-->', v
fname, lname, age, email = p # unpacking sequences (assigning each value in list p into own variables)
print ', '.join(names) # concatnating strings