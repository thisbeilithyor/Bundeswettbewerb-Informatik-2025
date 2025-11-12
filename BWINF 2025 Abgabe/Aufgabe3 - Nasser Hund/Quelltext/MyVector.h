#include "Point.h"

class MyVector {
    private:
        double x1, x2;
    public:
        MyVector(Point P1, Point P2);
        void setX1(double newX1);
        void setX2(double newX2);
        double getX1();
        double getX2();
};