#include "Point.h"

Point::Point(double x, double y) {
    Point::x = x;
    Point::y = y;
}

double Point::getX(){
    return Point::x;
}

double Point::getY(){
    return Point::y;
}

void Point::setX(double newX){
    Point::x = newX;
}

void Point::setY(double newY){
    Point::y = newY;
}