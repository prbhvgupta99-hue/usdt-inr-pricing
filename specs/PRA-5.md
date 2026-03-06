# Specification: PRA-5 - Read Log Files

## Problem Statement

Need to implement functionality to read and parse log files from the filesystem for USDT INR pricing analysis.

## Implementation Outline

1. Create `src/log_reader/` module
2. Implement `LogReader` class with methods:
   - `read_file(path)` - Read a single log file
   - `read_directory(path)` - Read all log files in a directory
   - `parse_lines(lines)` - Parse log lines into structured data
3. Support common log formats (JSON, plain text)
4. Handle file encoding and errors gracefully

## Acceptance Criteria

- [ ] Can read a single log file from path
- [ ] Can read all log files from a directory
- [ ] Parses JSON log lines correctly
- [ ] Parses plain text log lines correctly
- [ ] Handles missing files gracefully (raises FileNotFoundError)
- [ ] Handles encoding errors gracefully

## Unit Test Requirements

- Test reading a single file
- Test reading multiple files from directory
- Test JSON parsing
- Test plain text parsing
- Test error handling for missing files

## Integration Test Requirements

- Test with actual log files on filesystem

## Performance Expectations

- Should handle log files up to 100MB
- Should process 1000+ lines per second
