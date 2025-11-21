#include <stdio.h> 		// input output functions
#include <stdlib.h>		// rand (), srand () keliye
#include <string.h>		// str
#include <time.h>		// clock ()
#include <unistd.h>		// sleep function keliye

#define NUM_SENTENCES 15

// Sentences
char *sentence[NUM_SENTENCES] = {
    // BASIC LEVEL (0–4)
    "Practice makes perfect.",
    "Coding improves problem solving.",
    "Typing fast needs practice.",
    "Python is easy and powerful.",
    "An apple a day keeps the doctor away.", 

    // MEDIUM LEVEL (5-9)
    "Programming becomes easier with consistency and patience.",
    "Typing accuracy increases when you avoid looking at the keyboard.",
    "Creativity grows when you experiment with different coding ideas.",
    "Proper posture and hand hand alignment are critical for long term comfort.",
    "Self care is an important thing which we usually ignore.",

    // HARD LEVEL (10-14)
    "Mastering algorithms requires deep understanding, persistence, and continuous practice.",
    "High typing speed is achieved through rhythm, focus, and consistent daily training.",
    "Debugging complex code demands patience, attention to detail, and logical reasoning.",
    "Just staying one day ahead of yesterday is true win for an individual.",
    "While I was studying for my exam, my friends were watching a movie."
};

// -------------------- MIN–FUNCTIONS --------------------

int min(int a, int b) { return (a < b) ? a : b; }
int min3(int a, int b, int c) { return min(min(a, b), c); }		// min3 inn teeno mai sab se chota wala le ga 
																// min 2 dafa isliye use kiya hai taake code zyada complex na ho
// -------------------- EDIT DISTANCE --------------------

int editDistance(const char *original, const char *typed) {
    int len1 = strlen(original);		// to store original sentence
    int len2 = strlen(typed);			// to store typed sentence

    int dp[len1 + 1][len2 + 1];			// table to help us keep track how many edits are required

    for (int i = 0; i <= len1; i++) dp[i][0] = i;
    for (int j = 0; j <= len2; j++) dp[0][j] = j;

    for (int i = 1; i <= len1; i++) {
        for (int j = 1; j <= len2; j++) {
            if (original[i - 1] == typed[j - 1]) {
                dp[i][j] = dp[i - 1][j - 1];
            } else {
                dp[i][j] = 1 + min3(
                    dp[i - 1][j],     // deletion
                    dp[i][j - 1],     // insertion
                    dp[i - 1][j - 1]  // substitution
                );
            }
        }
    }

    return dp[len1][len2];
}

// -------------------- TIMER --------------------

double getTimeTaken(char *typed) {
    clock_t start, end;

    printf("\n  Start typing below:\n>> ");

    start = clock();
    fgets(typed, 200, stdin);
    end = clock();

    typed[strcspn(typed, "\n")] = '\0';
    return (double)(end - start) / CLOCKS_PER_SEC;
}

// -------------------- COUNTDOWN --------------------

void countdown() {
    printf("\n  Get Ready!\n");
    for (int i = 3; i >= 1; i--) {
        printf("  Starting in %d...\n", i);
        sleep(1);
    }
    printf("\n  GO!!!\n");
}

// -------------------- CHOOSE LEVEL --------------------

int pickLevel() {
    int level;
    printf("\n  Select Difficulty Level:\n");
    printf("    1. Easy   (short sentence)\n");
    printf("    2. Medium (normal sentence)\n");
    printf("    3. Hard   (long sentence)\n");
    printf("\n  Enter choice: ");
    scanf("%d", &level);
    getchar(); // remove enter

    if (level < 1 || level > 3) level = 1;
    return level;
}

// -------------------- MAIN GAME LOOP --------------------

void playGame() {
    srand(time(NULL));

    int level = pickLevel();
    int index;

    if (level == 1)
        index = rand() % 5;          // Easy
    else if (level == 2)
        index = 5 + (rand() % 5);    // Medium
    else
        index = 10 + (rand() % 5);    // Hard

    char typed[200];
    double timeTaken;
    int errors;

    printf("\n  Your sentence:\n\n\"%s\"\n", sentence[index]);

    countdown();

    timeTaken = getTimeTaken(typed);
    if (timeTaken <= 0) timeTaken = 0.01;

    errors = editDistance(sentence[index], typed);

    int totalCharacters = strlen(sentence[index]);
    double accuracy = ((double)(totalCharacters - errors) / totalCharacters) * 100;
    if (accuracy < 0) accuracy = 0;

    double words = totalCharacters / 5.0;
    double wpm = (words / timeTaken) * 60;

    printf("\n  =========== RESULTS ===========\n");
    printf("  |Time Taken    : %.2f sec\t|\n", timeTaken);
    printf("  |Speed         : %.2f WPM\t|\n", wpm);
    printf("  |Accuracy      : %.2f%%\t|\n", accuracy);
    printf("  |Errors        : %d\t\t|\n", errors);
    printf("  |Level Played  : %s\t|\n", (level == 1 ? "Easy" : (level == 2 ? "Medium" : "Hard")));
    printf("  ===============================\n");
}

// -------------------- MAIN --------------------

int main() {
    while (1) {
        printf("\n\n  ====== TYPING SPEED TEST GAME ======\n");
        playGame();

        printf("\n  Play again? (y/n): ");
        char ch;
        scanf(" %c", &ch);
        getchar();

        if (ch != 'y' && ch != 'Y') {
            printf("\n  Thanks for playing! Goodbye.\n");
            break;
        }
    }
    return 0;
}