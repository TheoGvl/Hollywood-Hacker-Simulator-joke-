import flet as ft

# --- The "database" of fake code ---
# Expanded with network sockets, memory allocation, and hex arrays to look highly technical.
FAKE_CODE = """
#include <iostream>
#include <windows.h>
#include <crypto.h>
#include <sys/socket.h>
#include <netinet/in.h>

using namespace std;

#define MAX_BUFFER_SIZE 4096
#define ENCRYPTION_KEY 0x8F3B9A

struct PacketHeader {
    uint32_t magic;
    uint16_t version;
    uint16_t flags;
};

void bypass_mainframe_security(string target_ip) {
    cout << "[*] Initiating override sequence on " << target_ip << "..." << endl;
    for(int i=0; i<100; i+=12) {
        cout << "Decrypting hash block " << i << ": ";
        cout << "0x" << hex << (i * 384729) << " [OK]" << endl;
    }
    cout << "[+] Firewall breached. Injecting payload..." << endl;
}

bool establish_reverse_shell(int port) {
    cout << "[*] Binding to local port " << port << "..." << endl;
    int sockfd = socket(AF_INET, SOCK_STREAM, 0);
    if (sockfd < 0) {
        cout << "[!] Socket creation failed. Retrying..." << endl;
        return false;
    }
    cout << "[+] Socket bound successfully. Awaiting connection..." << endl;
    return true;
}

void inject_shellcode(void* target_memory) {
    unsigned char shellcode[] = {
        0x31, 0xc0, 0x50, 0x68, 0x2f, 0x2f, 0x73, 0x68,
        0x68, 0x2f, 0x62, 0x69, 0x6e, 0x89, 0xe3, 0x50,
        0x53, 0x89, 0xe1, 0xb0, 0x0b, 0xcd, 0x80
    };
    cout << "[*] Writing " << sizeof(shellcode) << " bytes to memory address " << target_memory << endl;
    cout << "[+] Shellcode injected gracefully." << endl;
}

int main() {
    cout << "CONNECTING TO SECURE SERVER..." << endl;
    bypass_mainframe_security("192.168.1.104");
    
    if (establish_reverse_shell(4444)) {
        cout << "[*] Reverse shell active. Escalating privileges..." << endl;
    }

    // Extracting encrypted passwords
    while(true) {
        void* mem_ptr = allocate_memory_buffer(MAX_BUFFER_SIZE);
        inject_shellcode(mem_ptr);
        inject_dll("kernel_override.dll");
        fetch_admin_credentials();
        disable_security_logs();
    }
    return 0;
}
"""

def main(page: ft.Page):
    # --- Window Settings ---
    page.title = "Terminal - Root Access"
    page.bgcolor = "black"  
    page.padding = 20
    page.window.width = 900
    page.window.height = 600

    # Variable (in a list to be easily mutable inside the event handler) to track our position in the text
    current_index = [0]
    
    # The text element that will gradually fill up
    terminal_text = ft.Text(
        value="[root@localhost ~]# ", 
        color="greenAccent400", 
        font_family="Consolas", 
        size=16
    )
    
    # Use ListView to enable automatic scrolling downwards as text is added
    terminal_view = ft.ListView(
        controls=[terminal_text],
        expand=True,
        auto_scroll=True 
    )

    # --- The Success Message (Hidden initially) ---
    access_granted = ft.Container(
        content=ft.Text("ACCESS GRANTED", size=50, weight=ft.FontWeight.BOLD, color="white"),
        bgcolor="red800",
        padding=30,
        border_radius=10,
        visible=False, 
        border=ft.border.all(5, "white")
    )

    # Use Stack to place the Success Message ON TOP of the Terminal
    main_stack = ft.Stack(
        controls=[
            terminal_view,
            ft.Container(content=access_granted, alignment=ft.Alignment(0, 0)) 
        ],
        expand=True
    )
    page.add(main_stack)

    # --- Keyboard Event Handler ---
    def on_keyboard(e: ft.KeyboardEvent):
        # If the message has already appeared, stop doing anything
        if access_granted.visible:
            return 

        # If Enter is pressed, REVEAL THE MESSAGE!
        if e.key == "Enter":
            access_granted.visible = True
            page.update()
            return

        # For every key pressed, print a chunk of characters to simulate fast typing
        chars_to_add = 12
        start = current_index[0]
        end = start + chars_to_add
        
        # If we reach the end of the fake code, start over from the beginning
        if end >= len(FAKE_CODE):
            current_index[0] = 0
            terminal_text.value += "\n[root@localhost ~]# "
        else:
            terminal_text.value += FAKE_CODE[start:end]
            current_index[0] = end
        
        page.update()

    # Instruct Flet to listen to all keyboard input on the page
    page.on_keyboard_event = on_keyboard

# Application Entry Point
if hasattr(ft, 'run'):
    ft.run(main)
else:
    ft.app(target=main)