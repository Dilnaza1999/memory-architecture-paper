section .data
	row1 db '      +         HAPPY    ', 10
	row2 db '     +++       NEW YEAR  ', 10
	row3 db '   +++++++       2027    ', 10
	row4 db ' +++++++++++             ', 10
	row5 db '     ||                  ', 10

	section .text
	global _start
	_start:
	mov rax, 1
	mov rdi, 1
	mov rsi, row1
	mov rdx, 26
	syscall

	mov rax, 1
	mov rdi, 1
	mov rsi, row2
	mov rdx, 26
	syscall

	mov rax, 1
	mov rdi, 1
	mov rsi, row3
	mov rdx, 26
	syscall

	mov rax, 1
	mov rdi, 1
	mov rsi, row4
	mov rdx, 26
	syscall

	mov rax, 1
	mov rdi, 1
	mov rsi, row5
	mov rdx, 26
	syscall

mov rax, 60
xor rdi, rdi
syscall
