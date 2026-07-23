package com.nextgen.interviewer.model;

import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface InterviewQuestionRepository extends JpaRepository<InterviewQuestion, Long> {
    // Triple Filter Query: Company + Topic + Difficulty
    List<InterviewQuestion> findByCompanyNameIgnoreCaseAndTopicIgnoreCaseAndDifficultyIgnoreCase(
            String companyName, String topic, String difficulty);
}
