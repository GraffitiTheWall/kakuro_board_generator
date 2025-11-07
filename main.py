import random;
from reportlab.pdfgen import canvas;
from reportlab.lib import colors;
class KakuroGenerator : 
    def __init__(self) : 
        self.board = [[0,0,-1,-1,0,0,0],
                      [0,0,-1,0,0,0,0],
                      [0,0,0,0,0,-1,-1],
                      [-1,0,0,-1,0,0,-1],
                      [-1,-1,0,0,0,0,0],
                      [0,0,0,0,-1,0,0],
                      [0,0,0,-1,-1,0,0]]; 
    def is_possible(self , curr_i , curr_j , curr_num) : 
        #a horizontal check.
        t_j = curr_j;
        while self.board[curr_i][t_j] != -1 and t_j < len(self.board[curr_i]) - 1 : 
            t_j += 1;

            if self.board[curr_i][t_j] == curr_num : 
                return False;
        t_j = curr_j;
        while self.board[curr_i][t_j] != -1 and t_j > 0 : 
            t_j -= 1;
            if self.board[curr_i][t_j] == curr_num : 
                return False;
        #a vertical check;
        t_i = curr_i;
        while self.board[t_i][curr_j] != -1 and t_i < len(self.board) - 1 : 
            t_i += 1;
            if self.board[t_i][curr_j] == curr_num : 
                return False;
        t_i = curr_i;
        while self.board[t_i][curr_j] != -1 and t_i > 0 :  
            t_i -= 1;
            if self.board[t_i][curr_j] == curr_num : 
                return False;
        return True;
    def fill_in_the_board(self) :
        for curr_i in range(len(self.board)) : 
            for curr_j in range(len(self.board[curr_i])) : 
                curr_cell = self.board[curr_i][curr_j];
                if curr_cell == -1 : 
                    continue;
                while True : 
                    curr_num = random.randint(1 , 9);
                    if self.is_possible(curr_i , curr_j , curr_num) == True : 
                        self.board[curr_i][curr_j] = curr_num;
                        break;
    def create_sum_numbers(self) : 
        self.side_left = {};
        for curr_i in range(len(self.board)) : 
            curr_j = 0;
            while curr_j < len(self.board[curr_i]) : 
                while curr_j < len(self.board[curr_i]) and self.board[curr_i][curr_j] == -1 : 
                    curr_j += 1;
                standing_coord = (curr_i , curr_j);
                side_left_sums = 0;
                while curr_j < len(self.board[curr_i]) and self.board[curr_i][curr_j] != -1 : 
                    side_left_sums += self.board[curr_i][curr_j];
                    curr_j += 1;
                self.side_left[standing_coord] = side_left_sums;
        self.top_sides = {};
        for curr_j in range(len(self.board[0])) : 
            curr_i = 0;
            while curr_i < len(self.board) : 
                while curr_i < len(self.board) and self.board[curr_i][curr_j] == -1 : 
                    curr_i += 1;
                standing_coord = (curr_i , curr_j);
                sum_top_sides = 0;
                while curr_i < len(self.board) and self.board[curr_i][curr_j] != -1 : 
                    sum_top_sides += self.board[curr_i][curr_j];
                    curr_i += 1;
                self.top_sides[standing_coord] = sum_top_sides;
    def draw_out_the_game_board(self) : 
        cs = 40;
        pdf = canvas.Canvas("kakuro_game_board.pdf" , pagesize = (60 * len(self.board[0]) , 60 * len(self.board)));
        self.board = self.board[::-1];
        pdf.setFont("Helvetica", 13);
        for i in range(len(self.board)) : 
            for j in range(len(self.board[i])) : 
                curr_cell = self.board[i][j];
                shift_pixels = cs
                if curr_cell == -1 :  
                    pdf.rect(j * cs + cs - 8  + shift_pixels , i * cs + cs - 8  + shift_pixels ,  cs , cs , stroke = 1 , fill = 1);
                else : 
                    tempf_x = 8;
                    tempf_y = 8;
                    pdf.line(j * cs + cs - tempf_x + shift_pixels , i * cs + cs - tempf_y + shift_pixels , j * cs + (cs * 2) - tempf_x + shift_pixels , i * cs + cs - tempf_y + shift_pixels);
                    pdf.line(j * cs + cs - tempf_x + shift_pixels , i * cs + cs - tempf_y + shift_pixels , j * cs + cs - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels);
                    pdf.line(j * cs + (cs * 2) - tempf_x + shift_pixels , i * cs + cs - tempf_y + shift_pixels , j * cs + (cs * 2) - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels);
                    pdf.line(j * cs + cs - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels , j * cs + (cs * 2) - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels);
        pdf.setStrokeColor(colors.green);
        pdf.setFont("Helvetica" , 8);
        pdf.setFillColor(colors.green);
        for i in range(len(self.board)) : 
            for j in range(len(self.board[i])) : 
                shift_pixels = cs
                tempf_x = 8;
                tempf_y = 8;
                if (len(self.board) - i - 1 , j) in self.side_left : 
                    pdf.line(j * cs + 0 - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels , j * cs + cs - tempf_x + shift_pixels , i * cs + cs - tempf_y + shift_pixels);
                    pdf.line(j * cs + cs - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels , j * cs + 0 - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels);
                    pdf.drawString(j * cs + cs - 20 + shift_pixels , i * cs + cs + 10  + shift_pixels , str(self.side_left[ (len(self.board) - i - 1 , j)]));
                if (len(self.board) - i - 1 , j) in self.top_sides : 
                    pdf.line(j * cs + cs - tempf_x + shift_pixels , i * cs + (cs * 3) - tempf_y + shift_pixels , j * cs + (cs * 2) - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels);
                    pdf.line(j * cs + cs - tempf_x + shift_pixels , i * cs + (cs * 3) - tempf_y + shift_pixels , j * cs + cs - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels);
                    pdf.drawString(j * cs + cs - 5 + shift_pixels , i * cs + cs + 40  + shift_pixels , str(self.top_sides[ (len(self.board) - i - 1 , j)]));
        pdf.save();
    def draw_out_the_ans_board(self) : 
        pdf = canvas.Canvas("kakuro_ans_board.pdf"  , pagesize = (60 * len(self.board[0]) , 60 * len(self.board)));
        pdf.setFont("Helvetica", 10);
        for i in range(len(self.board)) : 
            for j in range(len(self.board[i])) : 
                curr_cell = self.board[i][j];
                cs = 40;
                shift_pixels = cs
                if curr_cell == -1 :  
                    pdf.rect(j * cs + cs - 8  + shift_pixels , i * cs + cs - 8  + shift_pixels ,  cs , cs , stroke = 1 , fill = 1);
                else : 
                    tempf_x = 8;
                    tempf_y = 8;
                    pdf.drawString(j * cs + cs  + shift_pixels + tempf_x , i * cs + cs  + shift_pixels + tempf_y , str(curr_cell));
                    pdf.line(j * cs + cs - tempf_x + shift_pixels , i * cs + cs - tempf_y + shift_pixels , j * cs + (cs * 2) - tempf_x + shift_pixels , i * cs + cs - tempf_y + shift_pixels);
                    pdf.line(j * cs + cs - tempf_x + shift_pixels , i * cs + cs - tempf_y + shift_pixels , j * cs + cs - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels);
                    pdf.line(j * cs + (cs * 2) - tempf_x + shift_pixels , i * cs + cs - tempf_y + shift_pixels , j * cs + (cs * 2) - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels);
                    pdf.line(j * cs + cs - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels , j * cs + (cs * 2) - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels);
        pdf.setStrokeColor(colors.green);
        pdf.setFont("Helvetica" , 8);
        pdf.setFillColor(colors.green);
        for i in range(len(self.board)) : 
            for j in range(len(self.board[i])) : 
                shift_pixels = cs
                tempf_x = 8;
                tempf_y = 8;
                if (len(self.board) - i - 1 , j) in self.side_left : 
                    pdf.line(j * cs + 0 - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels , j * cs + cs - tempf_x + shift_pixels , i * cs + cs - tempf_y + shift_pixels);
                    pdf.line(j * cs + cs - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels , j * cs + 0 - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels);
                    pdf.drawString(j * cs + cs - 20 + shift_pixels , i * cs + cs + 10  + shift_pixels , str(self.side_left[ (len(self.board) - i - 1 , j)]));
                if (len(self.board) - i - 1 , j) in self.top_sides : 
                    pdf.line(j * cs + cs - tempf_x + shift_pixels , i * cs + (cs * 3) - tempf_y + shift_pixels , j * cs + (cs * 2) - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels);
                    pdf.line(j * cs + cs - tempf_x + shift_pixels , i * cs + (cs * 3) - tempf_y + shift_pixels , j * cs + cs - tempf_x + shift_pixels , i * cs + (cs * 2) - tempf_y + shift_pixels);
                    pdf.drawString(j * cs + cs - 5 + shift_pixels , i * cs + cs + 40  + shift_pixels , str(self.top_sides[ (len(self.board) - i - 1 , j)]));
        pdf.save();

board = KakuroGenerator();
board.fill_in_the_board();
board.create_sum_numbers();
board.draw_out_the_game_board();
board.draw_out_the_ans_board();
