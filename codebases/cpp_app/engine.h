#pragma once
#include "vec.h"

struct Engine {
    Vec state;
    void step();
};
