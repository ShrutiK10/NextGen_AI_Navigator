package com.nextgen.interviewer;

import com.nextgen.LoginRequest;
import com.nextgen.AuthResponse;
import com.nextgen.JwtUtil;
import com.nextgen.interviewer.model.User;
import com.nextgen.interviewer.service.UserDashboardService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.bind.annotation.GetMapping;

import java.util.Optional;

@RestController
@RequestMapping("/api/auth")
@CrossOrigin(origins = "*")
public class UserDashboardController {

    private static final Logger log = LoggerFactory.getLogger(UserDashboardController.class);

    @Autowired
    private UserDashboardService dashboardService;

    @Autowired
    private JwtUtil jwtUtil;

    // Route 1: Register (Terminal Log Added)
    @PostMapping("/register")
    public ResponseEntity<?> register(@RequestBody User user) {
        log.info(">>>> [TERMINAL LOG] Naya user register hone aaya hai! Email: {}, Role: {}", user.getEmail(), user.getRole());
        try {
            User registeredUser = dashboardService.registerUser(user);
            log.info(">>>> [TERMINAL LOG] SUCCESS: Naya user database mein save ho gaya! ID: {}", registeredUser.getId());
            return ResponseEntity.ok(registeredUser);
        } catch (Exception e) {
            log.error(">>>> [TERMINAL LOG] ERROR: Registration fail ho gaya! Reason: {}", e.getMessage());
            return ResponseEntity.badRequest().body(e.getMessage());
        }
    }

    // Route 2: Sign-In Endpoint (Terminal Log Added)
    @PostMapping("/login")
    public ResponseEntity<?> login(@RequestBody LoginRequest loginRequest) {
        log.info(">>>> [TERMINAL LOG] Login attempt! Email: {}", loginRequest.getEmail());
        try {
            String token = dashboardService.loginUser(loginRequest.getEmail(), loginRequest.getPassword());
            String role = jwtUtil.extractRole(token);
            log.info(">>>> [TERMINAL LOG] SUCCESS: Credentials correct! {} ke liye 1-Week Token issue kar diya hai.", role);
            return ResponseEntity.ok(new AuthResponse(token, role, "Sign-In Successful! Active for 1 Week."));
        } catch (Exception e) {
            log.error(">>>> [TERMINAL LOG] ERROR: Login failed! Reason: {}", e.getMessage());
            return ResponseEntity.status(401).body(e.getMessage());
        }
    }

    // Route 3: Secured Student Dashboard Endpoint
    @GetMapping("/student/dashboard/{id}")
    public ResponseEntity<?> getStudentDashboard(@PathVariable Long id, @RequestHeader("Authorization") String token) {
        log.info(">>>> [TERMINAL LOG] Student Dashboard Access Request for ID: {}", id);

        if (token == null || (token.startsWith("Bearer ") && jwtUtil.isTokenExpired(token.substring(7)))) {
            log.warn(">>>> [TERMINAL LOG] ACCESS DENIED: Token ya toh null hai ya expire ho chuka hai (1-Week Rule Triggered).");
            return ResponseEntity.status(401).body("Session Expired! Please Sign-In Again.");
        }

        Optional<User> user = dashboardService.getUserById(id);
        if (user.isPresent() && "STUDENT".equalsIgnoreCase(user.get().getRole())) {
            log.info(">>>> [TERMINAL LOG] SUCCESS: Dashboard data fetched for Student: {}", user.get().getEmail());
            return ResponseEntity.ok(user.get());
        }
        log.warn(">>>> [TERMINAL LOG] NOT FOUND: Student profile nahi mili for ID: {}", id);
        return ResponseEntity.status(404).body("Student profile nahi mili!");

    }
}