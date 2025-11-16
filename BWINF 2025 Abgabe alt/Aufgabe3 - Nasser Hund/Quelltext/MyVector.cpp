#include "MyVector.h"

MyVector::MyVector(Point P1, Point P2){
    this->setX1(P2.getX() - P1.getX());
    this->setX2(P2.getY() - P1.getY());
}

void MyVector::setX1(double newX1)
{
    MyVector::x1 = newX1;
}

void MyVector::setX2(double newX2){
    MyVector::x2 = newX2;
}

double MyVector::getX1(){
    return MyVector::x1;
}

double MyVector::getX2(){
    return MyVector::x2;
}