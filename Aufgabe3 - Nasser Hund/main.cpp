#include <iostream>
#include <fstream>
#include <string>
#include <sstream>
#include <vector>
#include <array>
#include <cmath>
#include "MyVector.h"

void printSeen(std::vector<std::vector<Point>> &seen){
    for (int i=0; i<seen.size(); i++){
        for (Point p : seen[i]){
            std::cout << p.getX() << ' ' << p.getY();
            std::cout << '\n';
        }
        std::cout << '\n';
    }
}

void printWege(std::vector<std::array<Point, 2>> &wege){
    for (int j=0; j<wege.size(); j++){
        for (Point p : wege[j]){
            std::cout << p.getX() << ',' << p.getY() << ' ';
        }
        std::cout << '\n';
    }
}

void sToArr(std::vector<int> &arr, std::string myString){
    std::istringstream iss(myString);
    int n;
    while(iss >> n){
        arr.push_back(n);
    }
}

void readTxtFile(std::vector<std::vector<Point>> &seen, std::vector<std::array<Point, 2>> &wege) {
    std::ifstream file("./A3_NasserHund/hund06.txt");
    std::string str;


    std::getline(file, str);
    int anzahlWeg = stoi(str);

    //Wege
    for(int i=0; i<anzahlWeg; i++){
        std::getline(file, str);
        std::vector<int> coord;
        sToArr(coord, str);
        wege.push_back({Point(coord[0], coord[1]), Point(coord[2], coord[3])});
    }

    //Seen
    std::getline(file, str);
    int anzahlSeen = stoi(str);

    for (int i=0; i<anzahlSeen; i++){
        std::getline(file, str);
        int anzahlSeeKoordinaten = stoi(str);

        std::vector<Point> currentSee;
        for (int j=0; j<anzahlSeeKoordinaten; j++){
            std::getline(file, str);
            std::vector<int> koordinate;
            sToArr(koordinate, str);
            currentSee.push_back(Point(koordinate[0], koordinate[1]));
        }

        seen.push_back(currentSee);
    }
}


double calculate_distance(Point PointA, Point PointB){
    double delta_x = (PointA.getX() - PointB.getX());
    double delta_y = (PointA.getY() - PointB.getY());
    return sqrt((delta_x*delta_x) + (delta_y*delta_y));
}

void calculate_all_distances(std::vector<std::vector<Point>> &seen, std::vector<std::array<Point, 2>> &wege) {
    std::vector<double> distances;
    for (int i=0; i<wege.size(); i++){
        Point W1 = wege[i][0], W2 = wege[i][1], L1(0, 0), L2(0, 0);

        for (int s=0; s<seen.size(); s++){
            for (int cs=0; cs<seen[s].size(); cs++){
                L1.setX(seen[s][cs].getX());
                L1.setY(seen[s][cs].getY());
                if (cs+1 < seen[s].size()) { L2.setX(seen[s][cs+1].getX()); L2.setY(seen[s][cs+1].getY()); }
                else { L2.setX(seen[s][0].getX()); L2.setY(seen[s][0].getY()); }

                distances.push_back(calculate_distance(W1, L1));
                distances.push_back(calculate_distance(W1, L2));
                distances.push_back(calculate_distance(W2, L1));
                distances.push_back(calculate_distance(W2, L2));
                
                Point P(0, 0);

                std::vector<Point> points = {W1, W2, L1, L2};

                for (int cp=0; cp<points.size(); cp++){
                    Point currentPoint = points[cp];

                    MyVector v = (cp<=1) ? MyVector(L1,L2) : MyVector(W1,W2);
                    Point VA1 = (cp<=1) ? L1 : W1;
                    Point VA2 = (cp<=1) ? L2 : W2;

                    if(v.getX1() == 0){
                        int p_y = currentPoint.getY();
                        if((p_y >= std::min(VA1.getY(), VA2.getY())) && p_y <= std::max(VA2.getY(), VA1.getY())){
                            P.setX(VA1.getX());
                            P.setY(p_y);
                            distances.push_back(calculate_distance(currentPoint, P));
                        }
                        continue;
                    }

                    double steigung_v = v.getX2() / v.getX1();

                    if (steigung_v == 0){
                        int p_x = currentPoint.getX();
                        if((p_x >= std::min(VA1.getX(), VA2.getX())) && p_x <= std::max(VA2.getX(), VA1.getX())) {
                            P.setX(p_x);
                            P.setY(VA1.getY());
                            distances.push_back(calculate_distance(currentPoint, P));
                        }
                        continue;
                    }

                    double t_v = VA1.getY() - steigung_v * VA1.getX();

                    double m_perp = -1 / steigung_v;
                    

                    double t_perp = currentPoint.getY() - m_perp * currentPoint.getX() ;

                    double p_x = (t_perp - t_v) / (steigung_v - m_perp);

                    if((p_x >= std::min(VA1.getX(), VA2.getX())) && p_x <= std::max(VA2.getX(), VA1.getX())) {
                        double p_y = steigung_v * p_x + t_v;
                        P.setX(p_x);
                        P.setY(p_y);
                        distances.push_back(calculate_distance(currentPoint, P));
                    }

                }
            }
        }
    }

    double min = distances[0];
    for(double d : distances) {
        if (d < min){
            min = d;
        }
    }

    std::cout << '\n' << "Leinenlänge: " << min;
    
}

int main(){
    std::vector<std::vector<Point>> seen;
    std::vector<std::array<Point, 2>> wege;

    readTxtFile(seen, wege);
    calculate_all_distances(seen, wege);

    return 0;
}

