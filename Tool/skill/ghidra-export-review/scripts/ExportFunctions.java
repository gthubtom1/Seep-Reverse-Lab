// Export function metadata and bounded decompilation to a new JSONL file.
// @category Seep
import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import java.io.BufferedWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.nio.file.StandardOpenOption;

public class ExportFunctions extends GhidraScript {
    private String quote(String value) {
        StringBuilder out = new StringBuilder("\"");
        for (int i = 0; i < value.length(); i++) {
            char c = value.charAt(i);
            switch (c) {
                case '\\': out.append("\\\\"); break;
                case '"': out.append("\\\""); break;
                case '\n': out.append("\\n"); break;
                case '\r': out.append("\\r"); break;
                case '\t': out.append("\\t"); break;
                default:
                    if (c < 0x20) out.append(String.format("\\u%04x", (int)c));
                    else out.append(c);
            }
        }
        return out.append('"').toString();
    }
    public void run() throws Exception {
        String[] args = getScriptArgs();
        if (args.length != 1 || currentProgram == null)
            throw new IllegalArgumentException("Expected current program and one new output path");
        DecompInterface dec = new DecompInterface();
        try {
            if (!dec.openProgram(currentProgram))
                throw new IllegalStateException("Decompiler cannot open program");
            try (BufferedWriter out = Files.newBufferedWriter(Paths.get(args[0]),
                    StandardCharsets.UTF_8, StandardOpenOption.CREATE_NEW, StandardOpenOption.WRITE)) {
                out.write("{\"kind\":\"metadata\",\"program\":" + quote(currentProgram.getName()) +
                    ",\"sample_sha256\":" + quote(String.valueOf(currentProgram.getExecutableSHA256())) +
                    ",\"language\":" + quote(currentProgram.getLanguageID().toString()) +
                    ",\"compiler\":" + quote(currentProgram.getCompilerSpec().getCompilerSpecID().toString()) +
                    ",\"base\":" + quote(currentProgram.getImageBase().toString()) + "}\n");
                FunctionIterator functions = currentProgram.getFunctionManager().getFunctions(true);
                while (functions.hasNext()) {
                    monitor.checkCancelled();
                    Function fn = functions.next();
                    String code = "";
                    String error = "";
                    try {
                        DecompileResults result = dec.decompileFunction(fn, 30, monitor);
                        if (result.decompileCompleted() && result.getDecompiledFunction() != null)
                            code = result.getDecompiledFunction().getC();
                        else error = "Decompiler incomplete: " + String.valueOf(result.getErrorMessage());
                    } catch (Exception exc) { error = exc.toString(); }
                    out.write("{\"kind\":\"function\",\"entry\":" + quote(fn.getEntryPoint().toString()) +
                        ",\"body_max\":" + quote(fn.getBody().getMaxAddress().toString()) +
                        ",\"name\":" + quote(fn.getName()) + ",\"status\":" + quote(error.isEmpty() ? "ok" : "error") +
                        ",\"decompiled\":" + quote(code) + ",\"error\":" + quote(error) + "}\n");
                }
            }
        } finally { dec.dispose(); }
    }
}
