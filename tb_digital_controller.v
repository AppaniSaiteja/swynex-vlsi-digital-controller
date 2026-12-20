`timescale 1ns/1ps
module tb_digital_controller;
    reg clk, reset, enable, input_a, input_b;
    wire output_y;
    integer errors = 0;
    digital_controller dut(clk, reset, enable, input_a, input_b, output_y);
    always #5 clk = ~clk;

    task check;
        input expected;
        begin
            @(posedge clk); #1;
            if (output_y !== expected) begin
                $display("FAIL got=%b expected=%b", output_y, expected);
                errors = errors + 1;
            end else $display("PASS output_y=%b", output_y);
        end
    endtask

    initial begin
        clk=0; reset=1; enable=0; input_a=0; input_b=0;
        check(0); // reset
        reset=0; enable=1; input_a=1; input_b=1;
        check(1); // only active combination
        enable=0; check(0); // disabled
        enable=1; input_b=0; check(0); // input low
        reset=1; input_b=1; check(0); // reset priority
        if (errors == 0) $display("ALL TESTS PASSED");
        else $display("TESTS FAILED: %0d errors", errors);
        $finish;
    end
endmodule
