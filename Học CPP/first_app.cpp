#include <windows.h>

int WINAPI WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, 
				   LPSTR lpCmdLine, int nCmdShow)
{
	MessageBox(
		NULL,
		"Fuck C++",
		"My thought about C++",
		MB_OK | MB_ICONINFORMATION
	);
}
