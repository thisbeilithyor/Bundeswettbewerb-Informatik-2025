#include <iostream>
#include <fstream>
#include <string>
#include <sstream>
#include <vector>
#include <array>
#include <cmath>
#include <limits>
#include "MyVector.h"

double calculate_distance(Point a, Point b) {
    double dx = a.getX() - b.getX();
    double dy = a.getY() - b.getY();
    return std::sqrt(dx*dx + dy*dy);
}

// Projektion von Punkt auf Linie, überprüft ob auf dem Segment
bool is_projection_on_segment(Point proj, Point segA, Point segB) {
    double minX = std::min(segA.getX(), segB.getX());
    double maxX = std::max(segA.getX(), segB.getX());
    double minY = std::min(segA.getY(), segB.getY());
    double maxY = std::max(segA.getY(), segB.getY());

    return proj.getX() >= minX && proj.getX() <= maxX &&
           proj.getY() >= minY && proj.getY() <= maxY;
}

double point_to_segment_distance(Point p, Point segA, Point segB) {
    double x1 = segA.getX(), y1 = segA.getY();
    double x2 = segB.getX(), y2 = segB.getY();
    double x0 = p.getX(), y0 = p.getY();

    double dx = x2 - x1;
    double dy = y2 - y1;

    if (dx == 0 && dy == 0) {
        // Segment ist ein Punkt
        return calculate_distance(p, segA);
    }

    // Projektion des Punkts auf die Gerade
    double t = ((x0 - x1) * dx + (y0 - y1) * dy) / (dx*dx + dy*dy);

    if (t < 0) {
        return calculate_distance(p, segA);
    } else if (t > 1) {
        return calculate_distance(p, segB);
    }

    // Projektion liegt auf dem Segment
    Point proj(x1 + t * dx, y1 + t * dy);
    return calculate_distance(p, proj);
}

void calculate_all_distances(std::vector<std::vector<Point>> &seen, std::vector<std::array<Point, 2>> &wege) {
    double minDistance = std::numeric_limits<double>::max();

    for (const auto& weg : wege) {
        Point W1 = weg[0];
        Point W2 = weg[1];

        for (const auto& see : seen) {
            int n = see.size();
            for (int i = 0; i < n; i++) {
                Point L1 = see[i];
                Point L2 = see[(i + 1) % n];  // zyklisch

                // Punkt-zu-Punkt Distanzen
                minDistance = std::min(minDistance, calculate_distance(W1, L1));
                minDistance = std::min(minDistance, calculate_distance(W1, L2));
                minDistance = std::min(minDistance, calculate_distance(W2, L1));
                minDistance = std::min(minDistance, calculate_distance(W2, L2));

                // Punkt-zu-Strecke Distanzen
                minDistance = std::min(minDistance, point_to_segment_distance(W1, L1, L2));
                minDistance = std::min(minDistance, point_to_segment_distance(W2, L1, L2));
                minDistance = std::min(minDistance, point_to_segment_distance(L1, W1, W2));
                minDistance = std::min(minDistance, point_to_segment_distance(L2, W1, W2));
            }
        }
    }

    std::cout << "\nLeinenlänge: " << minDistance << '\n';
}
void sToArr(std::vector<int> &arr, std::string myString){
    std::istringstream iss(myString);
    int n;
    while(iss >> n){
        arr.push_back(n);
    }
}
void readTxtFile(std::vector<std::vector<Point>> &seen, std::vector<std::array<Point, 2>> &wege) {
    std::ifstream file("./A3_NasserHund/hund05.txt");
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
int main(){
    std::vector<std::vector<Point>> seen;
    std::vector<std::array<Point, 2>> wege;

    readTxtFile(seen, wege);
    calculate_all_distances(seen, wege);

    return 0;
}