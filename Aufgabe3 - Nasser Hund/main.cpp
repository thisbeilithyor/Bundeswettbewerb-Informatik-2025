#include <iostream>
#include <fstream>
#include <string>
#include <sstream>
#include <vector>
#include <array>
#include <cmath>

void printSeen(std::vector<std::vector<std::array<int, 2>>> seen){
    for (int i=0; i<seen.size(); i++){
        for (int j=0; j<seen[i].size(); j++){
            for (int x : seen[i][j]){
                std::cout << x << ' ';
            }
            std::cout << '\n';
        }
        std::cout << '\n';
    }
}

void printWege(std::vector<std::array<int, 4>> &wege){
    for (int j=0; j<wege.size(); j++){
        for (int x : wege[j]){
            std::cout << x << ' ';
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

void readTxtFile(std::vector<std::vector<std::array<int, 2>>> &seen,     std::vector<std::array<int, 4>> &wege) {
    std::ifstream file("./A3_NasserHund/hund06.txt");
    std::string str;


    std::getline(file, str);
    int anzahlWeg = stoi(str);

    //Wege
    for(int i=0; i<anzahlWeg; i++){
        std::getline(file, str);
        std::vector<int> coord;
        sToArr(coord, str);
        wege.push_back({coord[0], coord[1], coord[2], coord[3]});
    }

    //Seen
    std::getline(file, str);
    int anzahlSeen = stoi(str);

    for (int i=0; i<anzahlSeen; i++){
        std::getline(file, str);
        int anzahlSeeKoordinaten = stoi(str);

        std::vector<std::array<int, 2>> currentSee;
        for (int j=0; j<anzahlSeeKoordinaten; j++){
            std::getline(file, str);
            std::vector<int> koordinate;
            sToArr(koordinate, str);
            currentSee.push_back({koordinate[0], koordinate[1]});
        }

        seen.push_back(currentSee);
    }
}

void get_W1_W2(int W1[2], int W2[2], std::array<int, 4> wegpunkte){
    int counter = 0;
    for (int wegkoordinate : wegpunkte){
        if (counter < 2) W1[counter] = wegkoordinate;
        else W2[counter-2] = wegkoordinate;
        counter++;
    }
}

void get_L1(int L1[2], std::array<int, 2> &currentSee){
    int idx = 0;
    for (int xy : currentSee){
        L1[idx] = xy;
        idx++;
    }
}

void get_L2(int L2[2], std::array<int, 2> &currentSee){
    int idx = 0;
    for (int xy : currentSee){
        L2[idx] = xy;
        idx++;
    }   
}

double calculate_distance(int PointA[2], int PointB[2]){
    double d;
    double delta_x = (PointA[0] - PointB[0]);
    double delta_y = (PointA[1] - PointB[1]);
    d = sqrt((delta_x*delta_x) + (delta_y*delta_y));
    return d;
}

void calculate_all_distances(std::vector<std::vector<std::array<int, 2>>> &seen, std::vector<std::array<int, 4>> &wege) {
    std::vector<double> distances;
    for (int i=0; i<wege.size(); i++){
        // Point W1(0, 0);
        // Point W2(0, 0);
        int W1[2];
        int W2[2];
        get_W1_W2(W1, W2, wege[i]);

        int L1[2];
        int L2[2];

        for (int j=0; j<seen.size(); j++){
            for (int ko=0; ko<seen[j].size(); ko++){
                get_L1(L1, seen[j][ko]);
                if(ko+1 < seen[j].size()){
                    get_L2(L2, seen[j][ko+1]);
                }
                else {
                    get_L2(L2, seen[j][0]);
                }

                distances.push_back(calculate_distance(W1, L1));
                distances.push_back(calculate_distance(W1, L2));
                distances.push_back(calculate_distance(W2, L1));
                distances.push_back(calculate_distance(W2, L2));

                std::vector<std::array<int, 2>> points = {{W1[0], W1[1]}, {W2[0], W2[1]}, {L1[0], L1[1]}, {L2[0], L2[1]}};

                int myVector[2] = {{W1[0] - W2[0]}, {W1[1] - W2[1]}};
                std::cout << myVector[0];
                std::cout << myVector[1];

                break;
            }
            break;
        }
        break;
    }

    double min = distances[0];
    for(double d : distances) {
        if (d < min){
            min = d;
        }
    }

    std::cout << "Leinenlänge: " << min;
}

int main(){
    std::vector<std::vector<std::array<int, 2>>> seen;
    std::vector<std::array<int, 4>> wege;
    readTxtFile(seen, wege);
    printSeen(seen);
    std::cout << '\n';
    std::cout << '\n';

    calculate_all_distances(seen, wege);

    return 0;
}

class Point{
    private:
        int x, y;
    public:
        Point(int x, int y) {
            x = x;
            y = y;
        }

        int getX(){
            return x;
        }
        
        int getY(){
            return y;
        }

        void setX(int newX){
            x = newX;
        }

        void setY(int newY){
            y = newY;
        }
};