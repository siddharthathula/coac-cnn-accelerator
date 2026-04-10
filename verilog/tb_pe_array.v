`timescale 1ns / 1ps

module tb_pe_array();

    // Inputs explicitly initialized at time 0
    reg clk = 0;
    reg rst = 1;
    reg enable = 0;
    reg [7:0] data_in = 8'h00;
    reg [7:0] weight_in = 8'h00;
    reg [2:0] su_select = 3'b000;

    // Outputs
    wire [15:0] data_out;
    wire valid_out;

    // Instantiate DUT
    pe_array dut (
        .clk(clk),
        .rst(rst),
        .enable(enable),
        .data_in(data_in),
        .weight_in(weight_in),
        .su_select(su_select),
        .data_out(data_out),
        .valid_out(valid_out)
    );

    // Clock generation
    always #5 clk = ~clk;

    initial begin
        // Dump logic for waveforms
        $dumpfile("pe_array.vcd");
        $dumpvars(0, tb_pe_array);

        // Monitor
        $monitor("T=%0t | su_select=%0d | data_in=0x%h | weight_in=0x%h | data_out=0x%h | valid_out=%b",
                 $time, su_select, data_in, weight_in, data_out, valid_out);

        // Make doubly sure signals are reset
        rst = 1;
        enable = 0;
        data_in = 0;
        weight_in = 0;
        su_select = 0;
        
        // Wait 2 clocks then release reset
        repeat(2) @(posedge clk);
        rst = 0;

        // Wait 1 clock, start phase 1 (CK mode)
        @(posedge clk);
        enable = 1;
        su_select = 0;
        data_in = 8'hAA;
        weight_in = 8'h02;
        
        repeat(10) @(posedge clk);

        // Phase 2 (OX mode)
        su_select = 1;
        data_in = 8'h55;
        weight_in = 8'h04;
        
        repeat(10) @(posedge clk);

        // Phase 3 (Depthwise mode)
        su_select = 2;
        data_in = 8'hFF;
        weight_in = 8'h01;
        
        repeat(10) @(posedge clk);
        
        // Disable and finish
        enable = 0;
        repeat(3) @(posedge clk);
        
        $display("------------------------------------------------------------");
        $display("  Simulation complete");
        $display("------------------------------------------------------------");
        $finish;
    end

endmodule
