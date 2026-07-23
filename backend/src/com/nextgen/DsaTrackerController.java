package com.nextgen;

import com.nextgen.interviewer.model.DsaProblem;
import com.nextgen.interviewer.model.DsaProblemRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Optional;

@RestController
@RequestMapping("/api/dsa")
@CrossOrigin(origins = "*")
public class DsaTrackerController {

    @Autowired
    private DsaProblemRepository dsaRepository;

    // 1. Kisi specific topic ki saari problems read karna
    @GetMapping("/topic/{topicName}")
    public ResponseEntity<List<DsaProblem>> getProblemsByTopic(@PathVariable String topicName) {
        List<List<DsaProblem>> problems = List.of(dsaRepository.findByTopicNameIgnoreCase(topicName));
        return ResponseEntity.ok(dsaRepository.findByTopicNameIgnoreCase(topicName));
    }

    // 2. Pure global dashboard ki complete list read karna
    @GetMapping("/all")
    public ResponseEntity<List<DsaProblem>> getAllProblems() {
        return ResponseEntity.ok(dsaRepository.findAll());
    }

    // 3. Status update karna (UI par checkbox click hote hi complete handle trigger hoga)
    @PutMapping("/update/{id}")
    public ResponseEntity<?> updateProblemStatus(@PathVariable Long id, @RequestParam boolean completed) {
        Optional<DsaProblem> problemOpt = dsaRepository.findById(id);
        if (problemOpt.isPresent()) {
            DsaProblem problem = problemOpt.get();
            problem.setCompleted(completed);
            dsaRepository.save(problem);
            return ResponseEntity.ok("✅ Problem status updated to: " + (completed ? "COMPLETED" : "PENDING"));
        }
        return ResponseEntity.notFound().build();
    }
}
