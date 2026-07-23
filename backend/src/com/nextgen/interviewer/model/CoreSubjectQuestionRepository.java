package com.nextgen.interviewer.model;

import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface CoreSubjectQuestionRepository extends JpaRepository<CoreSubjectQuestion, Long> {
    // Subject aur Topic ke basis par case-insensitive search
    List<CoreSubjectQuestion> findBySubjectNameIgnoreCaseAndTopicNameIgnoreCase(String subjectName, String topicName);
}
