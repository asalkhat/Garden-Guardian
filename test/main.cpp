#include <iostream>
#include <fstream>
#include <cstring>
#include <string.h>
using namespace std;

const int fuc(int x, int y) const
{
    return x + y;
}

int fuc(double x, double y)
{
    return x + y;
}

int main()
{
    double x = fuc(4.6, 7.55);
    Class b;
    Class a;
    Class c = b;
    cout << x << endl;
}