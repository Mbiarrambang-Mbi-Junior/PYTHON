
DATA SEGMENT
    msg DB 'Hello, World!$'
DATA ENDS
CODE SEGMENT
    ASSUME CS:CODE, DS:DATA
START:
    MOV AX, DATA
    MOV DS, AX
    LEA DX, msg
    MOV AH, 09H
    INT 21H
END:
CODE ENDS
    END START
    ; Assemble with: ml /c /coff test.asm
    ; Link with: link /SUBSYSTEM:CONSOLE test.obj