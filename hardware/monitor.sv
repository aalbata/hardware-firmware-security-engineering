module monitor(
    input logic clk, reset, ready,
    input logic [2:0] channels,
    output logic pulse, vote, mismatch
);
    logic previous;
    always_ff @(posedge clk) begin
        if (reset) begin
            previous <= 0;
            pulse <= 0;
        end else begin
            pulse <= ready & ~previous;
            previous <= ready;
        end
    end
    always_comb begin
        vote = (channels[0] & channels[1]) |
               (channels[1] & channels[2]) |
               (channels[0] & channels[2]);
        mismatch = (channels != 3'b000) && (channels != 3'b111);
    end
endmodule
