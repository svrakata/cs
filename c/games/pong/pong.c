#include "raylib.h"

int main(void)
{

    const int win_w = 800;
    const int win_h = 450;

    const int paddle_w = 15;
    const int paddle_h = 80;
    const Color paddle_c = WHITE;

    const int ball_r = 8;
    const Color ball_c = WHITE;

    float ball_x = win_w / 2;
    float ball_y = win_h / 2;

    float ball_vx = 4;
    float ball_vy = 4;

    InitWindow(win_w, win_h, "Pong");
    SetTargetFPS(60);

    float y = 185;

    while (!WindowShouldClose())
    {
        if (IsKeyDown(KEY_UP))
            y -= 5;
        if (IsKeyDown(KEY_DOWN))
            y += 5;

        if (y <= 0)
        {
            y = 0;
        }
        else if (y >= win_h - paddle_h)
        {
            y = win_h - paddle_h;
        }

        if (ball_x <= 0)
        {
            ball_x = 0 + ball_r;
            ball_vx = 4;
        }

        if (ball_x >= win_w)
        {
            ball_x = win_w - ball_r;
            ball_vx = -4;
        }

        if (ball_y <= 0)
        {
            ball_y = 0 + ball_r;
            ball_vy = 4;
        }

        if (ball_y >= win_h)
        {
            ball_y = win_h - ball_r;
            ball_vy = -4;
        }

        ball_x += ball_vx;
        ball_y += ball_vy;

        BeginDrawing();
        ClearBackground(BLACK);
        DrawRectangle(20, (int)y, paddle_w, paddle_h, paddle_c);
        DrawCircle((int)ball_x, (int)ball_y, ball_r, ball_c);
        EndDrawing();
    }

    CloseWindow();
}