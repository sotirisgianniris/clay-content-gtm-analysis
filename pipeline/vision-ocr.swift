import AppKit
import Foundation
import Vision

struct OCRResult: Codable {
    let file: String
    let text: String
    let confidence: Float
}

let arguments = CommandLine.arguments
guard arguments.count >= 2 else {
    fputs("usage: vision-ocr.swift <image> [image ...]\n", stderr)
    exit(2)
}

for path in arguments.dropFirst() {
    autoreleasepool {
        guard let image = NSImage(contentsOfFile: path),
              let cgImage = image.cgImage(forProposedRect: nil, context: nil, hints: nil) else {
            fputs("image load failed: \(path)\n", stderr)
            let result = OCRResult(file: path, text: "", confidence: 0)
            emit(result)
            return
        }

        let request = VNRecognizeTextRequest()
        request.recognitionLevel = .accurate
        request.usesLanguageCorrection = true
        request.recognitionLanguages = ["en-US"]

        do {
            let handler = VNImageRequestHandler(cgImage: cgImage, options: [:])
            try handler.perform([request])
            let observations = request.results ?? []
            let lines = observations.compactMap { $0.topCandidates(1).first }
            let text = lines.map(\.string).joined(separator: "\n").trimmingCharacters(in: .whitespacesAndNewlines)
            let confidence = lines.isEmpty ? Float(0) : lines.map(\.confidence).reduce(0, +) / Float(lines.count)
            emit(OCRResult(file: path, text: text, confidence: confidence))
        } catch {
            fputs("Vision failed for \(path): \(error)\n", stderr)
            emit(OCRResult(file: path, text: "", confidence: 0))
        }
    }
}

func emit(_ value: OCRResult) {
    let encoder = JSONEncoder()
    if let data = try? encoder.encode(value), let line = String(data: data, encoding: .utf8) {
        print(line)
    }
}
