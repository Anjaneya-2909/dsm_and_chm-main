# stuff

doubly linked list merge sort thing.

## how to build

```
cmake .
make
./thing2
```

or just

```
g++ *.cpp src/*.cpp -o thing2
./thing2
```

## how to test

run `./test_thing` after building idk

## notes

- dont touch stuff.h the order of includes matters (somehow)
- the MERGESORT function is in CAPS because its IMPORTANT
- there might be a memory leak in test3 but its fine (its a test)
- TODO: fix the stack overflow on big lists (merge is recursive)
- TODO: rename variables to be less stupid (someday)
- TODO: add actual unit tests (we have tests but like, good ones)
- TODO: delete this readme and write a real one

## who wrote this

dave. and steve. and some other people. mostly dave.

## license

idk probably MIT or whatever
