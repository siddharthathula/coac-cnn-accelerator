`timescale 1ns / 1ps

module tb_pe_array();

    // Inputs
    reg clk;
    reg rst;
    reg enable;
    reg [7:0] data_in;
    reg [7:0] weight_in;
    reg [2:0] su_select;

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

    // Clock generation (10ns period)
    always #5 clk = ~clk;
    
    // Safety check for unknown 'X' states
    always @(negedge clk) begin
        if (!rst && enable) begin
            if (valid_out === 1'bx)
                $display("WARNING at T=%0t: valid_out went to 'X' (Unknown State)!", $time);
        end
    end

    initial begin
        // Explicitly initialize signals inside the initial block for strict simulator compatibility
        clk = 0;
        rst = 1;
        enable = 0;
        data_in = 8'h00;
        weight_in = 8'h00;
        su_select = 3'b000;

        // Dump logic for waveforms
        $dumpfile("pe_array.vcd");
        $dumpvars(0, tb_pe_array);

        // Monitor
        $monitor("T=%0t | su_select=%0d | data_in=0x%h | weight_in=0x%h | data_out=0x%h | valid_out=%b",
                 $time, su_select, data_in, weight_in, data_out, valid_out);

        // Hold reset high, then de-assert rst after exactly 20ns
        #20;
        rst = 0;

        // Ensure enable and data are driven AFTER the reset is released
        @(posedge clk);
        enable = 1;
        su_select = 0; // Phase 1 (CK mode)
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
