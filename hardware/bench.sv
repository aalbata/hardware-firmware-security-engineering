module bench;
    logic clk, reset, ready, pulse, vote, mismatch;
    logic [2:0] channels;
    monitor dut(.*);
    integer i;
    initial begin
        clk = 0; reset = 1; ready = 0; channels = 0;
        #5 clk = 1; #5 clk = 0;
        for (i=0; i<8; i=i+1) begin
            reset = 0; ready = i[1]; channels = i[2:0];
            #5 clk = 1; #5 clk = 0;
            if (vote !== ((i==3)||(i==5)||(i==6)||(i==7))) $fatal;
            if (mismatch !== ((i>0)&&(i<7))) $fatal;
            if (pulse !== ((i==2)||(i==6))) $fatal;
            $display("TRACE,%0d,%0d,%0d,%0d,%0d", i, ready, pulse, vote, mismatch);
        end
        $finish;
    end
endmodule
