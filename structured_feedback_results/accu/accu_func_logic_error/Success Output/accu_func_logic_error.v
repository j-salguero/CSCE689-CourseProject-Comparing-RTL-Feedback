
`timescale 1ns/1ns

module accu(
    input               clk         ,   
    input               rst_n       ,
    input       [7:0]   data_in     ,
    input               valid_in    ,
 
    output  reg         valid_out   ,
    output  reg [9:0]   data_out
);
    
   reg [1:0] count;
   reg [9:0] acc_reg;

   always @(posedge clk or negedge rst_n) begin
       if(!rst_n) begin
           count <= 0;
           acc_reg <= 0;
           valid_out <= 0;
           data_out <= 0;
       end
       else begin
           valid_out <= 0;
           if(valid_in) begin
               acc_reg <= acc_reg + data_in;
               count <= count + 1;
               if(count == 2'd3) begin
                   data_out <= acc_reg + data_in;
                   valid_out <= 1;
                   acc_reg <= 0;
                   count <= 0;
               end
           end
       end
   end

endmodule
