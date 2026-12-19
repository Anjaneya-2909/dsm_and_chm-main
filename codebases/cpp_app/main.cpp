#include "engine.h"
#include <iostream>

int main() {
    Engine e;
    e.step();
    std::cout << e.state.data.size() << "\n";
    return 0;
}
